#!/usr/bin/env python3
"""스토리 숨은그림 — 성우(mp3) 만들기.

catalog.json 의 각 테마에 대해 아래 음원을 edge-tts 로 만든다.

  themes/<id>/audio/<f|m>/intro.mp3        책 소개(intro 전체)
  themes/<id>/audio/<f|m>/ending.mp3       엔딩(완독 화면)
  themes/<id>/audio/<f|m>/p<쪽>.mp3        쪽 내레이션(story 문장 합본)
  themes/<id>/audio/<f|m>/p<쪽>_congrats.mp3  '모두 찾았어요' 축하 인사
  themes/<id>/audio/<f|m>/p<쪽>_<key>.mp3  소품 발견 대사(line)
  themes/<id>/audio/<f|m>/p<쪽>_<key>_hint.mp3  소품 힌트

이렇게 하면 성우를 남성으로 골랐을 때 시스템 TTS(여성 음성)로 떨어질 일이 없다.
이미 있는 파일은 건너뛴다(--force 로 다시 만든다).

사용:
  python3 make_audio.py                 # 전부
  python3 make_audio.py --theme alice   # 한 편만
  python3 make_audio.py --voice f       # 한 목소리만
  python3 make_audio.py --force         # 있는 것도 다시
  python3 make_audio.py --only-files list.txt|a.mp3,b.mp3   # 지정한 파일만
  python3 make_audio.py --write-catalog # catalog.json 의 audio 필드까지 갱신

문장 사이 쉼(v2.0.29):
  edge-tts 는 따옴표 닫힘 뒤 마침표(.' !' ?')나 숫자·분수 뒤 마침표(5/6.)가
  실제 문장 경계여도 0.2~0.4초만 쉬고 넘어간다. 그래서 문장을 직접 나눠
  (split_sentences) 문장마다 합성한 뒤 문장 사이에 0.85초 무음을 넣어 잇는다.
  소수점(3.14)·말줄임표(... …)·인라인 감탄("아하!" 하고)은 나누지 않는다.
  특수 대본 3곳(hello_baby_bird AnaNeural 혼합 · supoja_03 한글 발음 엔딩·3·4쪽 ·
  heart_words endingFallback 엔딩)은 아래 상수/함수가 그대로 보존한다.

문장 안 절 경계 쉼(v2.0.30):
  문장 안에서 쉼표 없이 접속어미로 이어지는 절 경계(예: '한숨을 쉬고 / 대접을')
  에서 성우가 쉬지 않고 붙여 읽는 곳을 clause_breaks.json 의 청크 목록대로 나눠
  합성하고, 청크 사이에 CLAUSE_GAP(0.52초) 무음을 넣는다. 청크를 이어 붙인 글자가
  원래 문장과 다르면(오래된 목록) 그 문장은 나누지 않고 통째로 읽는다.
"""
import argparse
import asyncio
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import edge_tts

VOICES = {
    "f": ("ko-KR-SunHiNeural", "-4%"),
    "m": ("ko-KR-InJoonNeural", "-4%"),
}

# 🌿 《보이지 않는 뿌리》 — '성우는 성우, 캐릭터는 성향'.
#    해설은 성우(f SunHi / m InJoon, -4%), 아이 대사(“…”)는 화자의 나이·성향에 맞춘
#    밝고 또랑또랑한 아이 목소리(edge-tts 에 한국어 아이 전용 음성이 없어 SunHiNeural 를
#    pitch +35Hz · rate +2% 로 올려 쓴다)로 나눠 합성한다. f·m 두 모드 모두 같은 아이 목소리.
QUOTE_SPLIT_THEMES = ("invisible_root",)
CHILD_VOICE = ("ko-KR-SunHiNeural", "+2%", "+35Hz")

# 문장 경계 뒤 무음(초).
SENTENCE_GAP = 0.85

# 문장 안 절 경계 뒤 무음(초). 문장 경계(SENTENCE_GAP 0.85)보다 짧다.
CLAUSE_GAP = 0.52

# 문장 끝으로 볼 수 있는 닫힘 문자들(따옴표·괄호).
_CLOSE_CHARS = "'\"”’」』)]"
# 따옴표 닫힘 뒤에 바로 붙는 용언/조사 — 인라인 감탄("아하!" 하고)은 문장 끝이 아니다.
_INLINE_FOLLOW = (
    "하고", "하며", "하면서", "하자", "해서", "하니", "하는", "한다", "했다",
    "라고", "이라고", "라며", "이라며", "하고서", "하곤", "하길", "하게",
)

# 🗣️ 영포극복 1호 《Hello, 아기 새야》 — 한국어 해설 + 영어 대사(en-US-AnaNeural) 혼합.
#    일반 한국어 단일 성우로 덮지 않는다. 조각 사이 간격은 SENTENCE_GAP(0.85초).
HELLO_BABY_BIRD_EN_VOICE = ("en-US-AnaNeural", "-4%")
HELLO_BABY_BIRD_SEGMENTS = {
    "p1": [
        ("ko", "아침 숲을 걷던 하루는 그루터기 위에서 작은 소리를 들었어요."),
        ("en", "Hello!"),
        ("ko", "하늘색 아기 새가 하루를 보고 있었지요."),
        ("ko", "하루는 영어가 무서워 입이 떨어지지 않았어요. 그래도 손을 흔들며 작게 따라 말했어요."),
        ("en", "Hello!"),
        ("ko", "아기 새가 폴짝 뛰며 웃었어요."),
    ],
    "p2": [
        ("ko", "개울 앞에 서자 아기 새가 하루를 올려다보며 말했어요."),
        ("en", "Please."),
        ("ko", "건너게 도와달라는 부탁이었지요."),
        ("ko", "하루는 두 손을 내밀어 아기 새를 조심히 안았어요. 부탁하는 말은, 손을 내미는 용기와 함께 건너는 말이었어요."),
    ],
    "p3": [
        ("ko", "과일나무 아래에서 하루는 아기 새에게 작은 조각을 건넸어요. 아기 새가 고개를 숙이며 말했어요."),
        ("en", "Thank you."),
        ("ko", "하루도 웃으며 따라 말했어요."),
        ("en", "Thank you."),
        ("ko", "고마운 마음은 말이 달라도, 눈빛으로 먼저 닿는 것이었어요."),
    ],
    "p4": [
        ("ko", "노을이 질 무렵, 아기 새는 큰 나무 위 둥지로 날아올랐어요. 그러고는 하루를 내려다보며 말했어요."),
        ("en", "See you!"),
        ("ko", "하루는 손을 크게 흔들었어요."),
        ("en", "See you!"),
        ("ko", "헤어지는 말이 아니라, 또 만나자는 약속이었어요."),
    ],
    "ending": [
        ("ko", "집에 돌아온 하루는 거울 앞에서 네 마디를 다시 말해 보았어요."),
        ("en", "Hello,"),
        ("en", "Please,"),
        ("en", "Thank you,"),
        ("en", "See you."),
        ("ko", "영어는 무서운 시험이 아니라, 마음을 건네는 다리였어요. 틀려도 괜찮아요. 한마디면, 시작이니까요."),
    ],
}

# 🍰 수포극복 3호 엔딩 — 화면 수식(catalog ending)은 그대로 두고, 성우는 한글 발음 대본으로 읽는다.
SUPOJA_03_ENDING_SCRIPT = (
    "지호와 소미는 서로 크기가 달라 다투던 케이크 조각이, 똑같이 여섯으로 나뉘자 사이좋게 한 접시에 모이는 걸 두 눈으로 보았어요. "
    "남은 한 조각은 민석 삼촌 몫! 열심히 도와준 지호는 육분의 삼을, 소미는 육분의 이를, 삼촌은 남은 육분의 일을 다 같이 맛있게 먹었어요. "
    "서로 다른 분모를 같게 맞추는 '통분'만 알면 분수 덧셈도 이제 하나도 무섭지 않답니다. "
    "오늘의 통분 핵심! 상대방 분모를 위와 아래에 똑같이 곱해 보세요. "
    "이분의 일은 위아래에 삼을 곱해서 육분의 삼! 삼분의 일은 위와 아래에 이를 곱해서 육분의 이! "
    "육분의 삼 더하기 육분의 이는 육분의 오, 그리고 육분의 육에서 육분의 오를 뺀 나머지 육분의 일은 삼촌 몫이에요!"
)
ENDING_SCRIPT_OVERRIDES = {
    "supoja_03_common_denominator": SUPOJA_03_ENDING_SCRIPT,
}

# 🍰 수포극복 3호 3·4쪽 — 화면 수식(catalog story)은 그대로 두고, 성우는 수식 기호(/, +, =)를
#    한글 발음으로 풀어 읽는다(2026-12-28: '=' 를 안 읽던 문제 → '육분의 삼 더하기 육분의 이는 육분의 오').
SUPOJA_03_P3_SCRIPT = (
    "삼촌이 지호의 세 조각과 소미의 두 조각을 커다란 접시 하나에 나란히 모았어요. "
    "그러자 접시 위에 똑같은 조각이 다섯 개! 한 자리만 딱 비어 있었지요. "
    "'분모가 같은 분수는 분자끼리 더하면 된단다.' 삼촌이 손가락으로 조각을 하나씩 짚었어요. "
    "'육분의 삼 더하기 육분의 이는 육분의 오. 여섯 조각 중 다섯 조각이 모였구나!' "
    "지호와 소미는 '아하!' 하고 동시에 손뼉을 쳤어요. "
    "크기가 달라서 더할 수 없던 두 분수가, 똑같이 여섯으로 나누고 나니 어느새 사이좋게 한 접시에 담겼어요. "
    "식탁 위에 숨은 소품 다섯 가지를 찾아 주세요."
)
SUPOJA_03_P4_SCRIPT = (
    "해가 지고 저녁 등불이 켜진 식탁에서 셋이 둘러앉았어요. "
    "지호 앞에는 육분의 삼, 소미 앞에는 육분의 이, 삼촌 앞에는 남은 육분의 일이 놓였지요. "
    "여섯 조각이 오손도손 제자리를 찾았답니다. "
    "'분모를 같게 맞췄더니, 크기도 비교하고 더하기도 술술!' 소미가 웃으며 포크를 번쩍 들었어요. "
    "지호도 덩달아 포크를 높이 들고 환하게 웃었지요. "
    "삼촌은 마지막 한 조각을 든 채 흐뭇하게 웃었어요. "
    "'이분의 일 더하기 삼분의 일은 육분의 오, 그리고 남은 육분의 일까지. 오늘 통분을 제대로 익혔구나!' "
    "식탁 위에 숨은 소품 다섯 가지를 찾아 주세요."
)
PAGE_SCRIPT_OVERRIDES = {
    "supoja_03_common_denominator": {
        3: SUPOJA_03_P3_SCRIPT,
        4: SUPOJA_03_P4_SCRIPT,
    },
}

ROOT = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(ROOT, "catalog.json")
CLAUSE_BREAKS_PATH = os.path.join(ROOT, "clause_breaks.json")


def _load_clause_breaks():
    """clause_breaks.json — 문장 -> [청크, ...] (전수 조사로 확인한 절 경계 목록)."""
    try:
        with open(CLAUSE_BREAKS_PATH, encoding="utf-8") as f:
            data = json.load(f)
        b = data.get("breaks") if isinstance(data, dict) else None
        return b if isinstance(b, dict) else {}
    except (OSError, ValueError):
        return {}


CLAUSE_BREAKS = _load_clause_breaks()


def load():
    with open(CATALOG, encoding="utf-8") as f:
        return json.load(f)


def rel(*parts):
    return "/".join(parts)


def split_sentences(text):
    """TTS 대본을 문장 단위로 나눈다.

    - 따옴표 닫힘 뒤 문장부호(.' !' ?')에서도 문장을 끝낸다.
    - 소수점(3.14), 말줄임표(... …), 인라인 감탄("아하!" 하고)은 쪼개지 않는다.
    """
    s = re.sub(r"\s+", " ", (text or "").strip())
    if not s:
        return []
    out = []
    start = 0
    i = 0
    n = len(s)
    while i < n:
        ch = s[i]
        if ch in ".!?":
            # 말줄임표(... .. …)는 문장 끝으로 보지 않는다.
            if ch == "." and ((i + 1 < n and s[i + 1] == ".") or (i > 0 and s[i - 1] == ".")):
                while i < n and s[i] == ".":
                    i += 1
                continue
            # 소수점(3.14)은 문장 끝이 아니다.
            if ch == "." and i > 0 and s[i - 1].isdigit() and i + 1 < n and s[i + 1].isdigit():
                i += 1
                continue
            j = i
            while j < n and s[j] in ".!?":
                j += 1
            k = j
            while k < n and s[k] in _CLOSE_CHARS:
                k += 1
            if k < n and not s[k].isspace():
                i = j
                continue
            nxt = s[k:].lstrip()
            # '아하!' 하고 / '내 몫이 더 커!' 하고 처럼 뒤에 용언이 바로 붙으면 인라인.
            if k > j and nxt:
                word = nxt.split(" ", 1)[0].strip(".,!?")
                if word in _INLINE_FOLLOW:
                    i = j
                    continue
            sent = s[start:k].strip()
            if sent:
                out.append(sent)
            start = k
            while start < n and s[start].isspace():
                start += 1
            i = start
            continue
        i += 1
    rest = s[start:].strip()
    if rest:
        out.append(rest)
    return out


def ending_text(theme):
    """엔딩 성우 대본 — 특수 대본/치환 토큰 규칙 보존."""
    tid = theme.get("id")
    if tid in ENDING_SCRIPT_OVERRIDES:
        return ENDING_SCRIPT_OVERRIDES[tid]
    ending = (theme.get("ending") or "").strip()
    fallback = (theme.get("endingFallback") or "").strip()
    if "{name}" in ending and fallback:
        return fallback
    return ending


def page_story_text(theme, page_no, story):
    """쪽 내레이션 성우 대본 — 화면 수식(catalog story)은 그대로 두고, 특수 대본이 있으면 그것으로 읽는다."""
    override = (PAGE_SCRIPT_OVERRIDES.get(theme.get("id")) or {}).get(page_no)
    return override if override else story


def special_segments(theme, key):
    """특수 혼합 음원(한국어 해설 + 원어민 영어) 조각 목록. 없으면 None."""
    if theme.get("id") == "hello_baby_bird":
        return HELLO_BABY_BIRD_SEGMENTS.get(key)
    return None


def quote_segments(theme, text):
    """따옴표 대사(“…”)를 성우 해설과 아이 대사로 나눈 (화자, 글) 조각 목록. 없으면 None.

    화자: 'narr'(성우) / 'child'(아이 목소리). QUOTE_SPLIT_THEMES 테마에만 적용한다.
    """
    if theme.get("id") not in QUOTE_SPLIT_THEMES or not text:
        return None
    segs = []
    pos = 0
    found = False
    for m in re.finditer(r"“([^”]+)”", text):
        found = True
        pre = text[pos:m.start()].strip()
        if pre:
            segs.append(("narr", pre))
        q = m.group(1).strip()
        if q:
            segs.append(("child", q))
        pos = m.end()
    if not found:
        return None
    tail = text[pos:].strip()
    if tail:
        segs.append(("narr", tail))
    return segs or None


def jobs(catalog, theme_filter=None, voice_filter=None):
    """(voice, out_path, text, segments) 목록. segments 가 있으면 혼합 음원."""
    out = []
    for theme in catalog["themes"]:
        tid = theme["id"]
        if theme_filter and tid != theme_filter:
            continue
        intro = " ".join(theme.get("intro") or []).strip()
        ending = ending_text(theme)
        for v in VOICES:
            if voice_filter and v != voice_filter:
                continue
            base = rel("themes", tid, "audio", v)
            if intro:
                out.append((v, os.path.join(ROOT, base, "intro.mp3"), intro, None))
            if ending:
                segs = special_segments(theme, "ending")
                out.append((v, os.path.join(ROOT, base, "ending.mp3"), None if segs else ending, segs))
        # 🔍 CSI 해설(lead)·용의자별 오답(wrong) 음원 — v1.0.15.
        #    없으면 앱이 시스템 TTS(기계음) 로 읽거나, 남성 성우 모드에서는 그냥 건너뛴다.
        case = theme.get("case") or {}
        suspects = [s for s in (case.get("suspects") or []) if isinstance(s, dict)]
        if suspects:
            culprit = next((s for s in suspects if s.get("id") == case.get("culprit")), None) \
                or next((s for s in suspects if s.get("right")), None)
            lead = (case.get("lead") or "").strip()
            if lead and culprit:
                text = "%s 님이 범인이에요. %s" % (culprit.get("name", ""), lead)
                for v in VOICES:
                    if voice_filter and v != voice_filter:
                        continue
                    out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "case_lead.mp3"), text, None))
            for s in suspects:
                wrong = (s.get("wrong") or "").strip()
                sid = str(s.get("id") or "")
                if not wrong or not sid:
                    continue
                for v in VOICES:
                    if voice_filter and v != voice_filter:
                        continue
                    out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "case_wrong_%s.mp3" % sid), wrong, None))
        for pi, page in enumerate(theme["pages"], 1):
            story = page_story_text(theme, pi, " ".join(page.get("story") or []).strip())
            congrats = (page.get("congrats") or "").strip()
            for v in VOICES:
                if voice_filter and v != voice_filter:
                    continue
                base = rel("themes", tid, "audio", v)
                if story:
                    segs = special_segments(theme, "p%d" % pi)
                    if segs is None:
                        segs = quote_segments(theme, story)
                    out.append((v, os.path.join(ROOT, base, "p%d.mp3" % pi), None if segs else story, segs))
                if congrats:
                    out.append((v, os.path.join(ROOT, base, "p%d_congrats.mp3" % pi), congrats, None))
            for item in page.get("items") or []:
                line = (item.get("line") or "").strip()
                hint = (item.get("hint") or "").strip()
                for v in VOICES:
                    if voice_filter and v != voice_filter:
                        continue
                    base = rel("themes", tid, "audio", v)
                    if line:
                        out.append((v, os.path.join(ROOT, base, "p%d_%s.mp3" % (pi, item["key"])), line, None))
                    if hint:
                        out.append((v, os.path.join(ROOT, base, "p%d_%s_hint.mp3" % (pi, item["key"])), hint, None))
        # 💕 연애 추리(match) v2.0.13 — 3·4단계 대사도 성우 mp3 로 읽는다(TTS 금지).
        #   · matchPairs[i].line   → m3_<id>.mp3      (3단계 소품 화살표)
        #   · matchLinks[i].line   → m4_<from>.mp3    (4단계 사람→소품 화살표)
        #   · matchCouples[i].line → couple_<n>.mp3   (진짜 한 커플)
        #   · matchAudio[key].line → <snake_key>.mp3  (공통 안내)
        for pr in theme.get("matchPairs") or []:
            line = (pr.get("line") or "").strip()
            pid = str(pr.get("id") or "").strip()
            if not line or not pid:
                continue
            for v in VOICES:
                if voice_filter and v != voice_filter:
                    continue
                out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "m3_%s.mp3" % pid), line, None))
        for lk in theme.get("matchLinks") or []:
            line = (lk.get("line") or "").strip()
            fid = str(lk.get("from") or "").strip()
            if not line or not fid:
                continue
            for v in VOICES:
                if voice_filter and v != voice_filter:
                    continue
                out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "m4_%s.mp3" % fid), line, None))
        for ci, cp in enumerate(theme.get("matchCouples") or []):
            line = (cp.get("line") or "").strip()
            if not line:
                continue
            for v in VOICES:
                if voice_filter and v != voice_filter:
                    continue
                out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "couple_%d.mp3" % (ci + 1)), line, None))
        for mk, mv in (theme.get("matchAudio") or {}).items():
            line = ((mv.get("line") if isinstance(mv, dict) else str(mv)) or "").strip()
            if not line:
                continue
            for v in VOICES:
                if voice_filter and v != voice_filter:
                    continue
                out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "%s.mp3" % _snake(mk)), line, None))
    return out


def _snake(s):
    """p3Intro → p3_intro (공통 대사 음원 파일 이름)."""
    out = []
    for i, ch in enumerate(str(s)):
        if ch.isupper() and i > 0:
            out.append("_")
        out.append(ch.lower())
    return "".join(out)


async def _synth(text, voice_name, rate, path, pitch="+0Hz"):
    await edge_tts.Communicate(text, voice_name, rate=rate, pitch=pitch).save(path)
    if not os.path.isfile(path) or os.path.getsize(path) < 1000:
        raise RuntimeError("빈 음원")


def _trim_wav(src, dst, sr, lead=0.02, tail=0.02):
    af = (
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=%s,"
        "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=%s,areverse"
        % (lead, tail)
    )
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", af,
         "-ar", str(sr), "-ac", "1", dst],
        check=True,
    )


def _concat_mp3(parts, gaps, out_path, sr, bitrate, loudnorm=False):
    """parts 를 이어 붙인다. gaps[i] 는 parts[i] 뒤에 끼울 무음 파일(없으면 None).
    gaps 가 문자열 하나면 모든 사이에 같은 무음을 넣는다(예전 호출과 호환)."""
    if isinstance(gaps, str):
        gaps = [gaps] * (len(parts) - 1) + [None]
    base_dir = os.path.dirname(next((g for g in gaps if g), parts[0]))
    lst = os.path.join(base_dir, "concat.txt")
    with open(lst, "w", encoding="utf-8") as f:
        for i, wp in enumerate(parts):
            f.write("file '%s'\n" % wp.replace("'", "'\\''"))
            g = gaps[i] if i < len(gaps) else None
            if g and i < len(parts) - 1:
                f.write("file '%s'\n" % g.replace("'", "'\\''"))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst]
    if loudnorm:
        cmd += ["-af", "loudnorm=I=-19.0:TP=-1.5:LRA=11"]
    cmd += ["-ar", str(sr), "-ac", "1", "-c:a", "libmp3lame", "-b:a", bitrate, "-f", "mp3", out_path]
    subprocess.run(cmd, check=True)


def _norm_sentence(s):
    return re.sub(r"[\s,]+", "", s or "")


def sentence_chunks(sent):
    """clause_breaks.json 에 있으면 청크 목록, 없으면 [문장] 그대로."""
    chunks = CLAUSE_BREAKS.get(sent)
    if isinstance(chunks, list) and len(chunks) >= 2:
        if _norm_sentence("".join(str(c) for c in chunks)) == _norm_sentence(sent):
            return [str(c) for c in chunks if str(c).strip()]
    return [sent]


async def _speak_sentences(voice, path, plan):
    """문장(또는 절)마다 합성 → 문장 사이 SENTENCE_GAP(0.85초), 절 사이 CLAUSE_GAP(0.52초)
    무음 삽입 → MP3(24kHz 모노 48kbps). plan = [[청크, ...], ...] (문장별)."""
    td = tempfile.mkdtemp(prefix="stt_sent_")
    try:
        sr = 24000
        gap_sent = os.path.join(td, "gap_sent.wav")
        gap_clause = os.path.join(td, "gap_clause.wav")
        for path_gap, sec in ((gap_sent, SENTENCE_GAP), (gap_clause, CLAUSE_GAP)):
            subprocess.run(
                ["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi",
                 "-i", "anullsrc=r=24000:cl=mono", "-t", str(sec), path_gap],
                check=True,
            )
        vname, rate = VOICES[voice]
        parts = []
        gaps = []  # gaps[i] = parts[i] 뒤에 넣을 무음 파일(마지막은 None)
        for si, chunks in enumerate(plan):
            for ci, ch in enumerate(chunks):
                i = len(parts)
                mp3p = os.path.join(td, "%03d.mp3" % i)
                wavp = os.path.join(td, "%03d.wav" % i)
                await _synth(ch, vname, rate, mp3p)
                _trim_wav(mp3p, wavp, sr)
                parts.append(wavp)
                if ci < len(chunks) - 1:
                    gaps.append(gap_clause)
                elif si < len(plan) - 1:
                    gaps.append(gap_sent)
                else:
                    gaps.append(None)
        tmp = path + ".part"
        _concat_mp3(parts, gaps, tmp, sr, "48k")
        if not os.path.isfile(tmp) or os.path.getsize(tmp) < 1000:
            raise RuntimeError("빈 음원")
        os.replace(tmp, path)
    finally:
        shutil.rmtree(td, ignore_errors=True)


async def _speak_segments(voice, path, segments):
    """특수 혼합 음원(한국어 해설 + 원어민 영어 조각) — 조각 사이 SENTENCE_GAP(0.85초)."""
    td = tempfile.mkdtemp(prefix="stt_seg_")
    try:
        sr = 44100
        gap = os.path.join(td, "gap.wav")
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi",
             "-i", "anullsrc=r=44100:cl=mono", "-t", str(SENTENCE_GAP), gap],
            check=True,
        )
        parts = []
        for i, (lang, text) in enumerate(segments):
            mp3p = os.path.join(td, "%02d.mp3" % i)
            wavp = os.path.join(td, "%02d.wav" % i)
            vname, rate = HELLO_BABY_BIRD_EN_VOICE if lang == "en" else VOICES[voice]
            await _synth(text, vname, rate, mp3p)
            _trim_wav(mp3p, wavp, sr, 0.04, 0.06)
            parts.append(wavp)
        tmp = path + ".part"
        _concat_mp3(parts, gap, tmp, sr, "96k", loudnorm=True)  # gap 문자열 → 모든 조각 사이 동일
        if not os.path.isfile(tmp) or os.path.getsize(tmp) < 1000:
            raise RuntimeError("빈 음원")
        os.replace(tmp, path)
    finally:
        shutil.rmtree(td, ignore_errors=True)


async def _speak_speaker_segments(voice, path, segments):
    """화자 조각(성우 해설 + 아이 대사) 합성 — 문장·조각 사이 SENTENCE_GAP(0.85초),
    절 사이 CLAUSE_GAP(0.52초) 무음 → MP3(24kHz 모노 48kbps). segments=[(화자, 글), ...]."""
    td = tempfile.mkdtemp(prefix="stt_spk_")
    try:
        sr = 24000
        gap_sent = os.path.join(td, "gap_sent.wav")
        gap_clause = os.path.join(td, "gap_clause.wav")
        for path_gap, sec in ((gap_sent, SENTENCE_GAP), (gap_clause, CLAUSE_GAP)):
            subprocess.run(
                ["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi",
                 "-i", "anullsrc=r=24000:cl=mono", "-t", str(sec), path_gap],
                check=True,
            )
        entries = []  # (speaker, chunk, gap_after)
        for si, (speaker, text) in enumerate(segments):
            sents = split_sentences(text)
            for s_i, sent in enumerate(sents):
                chunks = sentence_chunks(sent)
                for c_i, ch in enumerate(chunks):
                    if c_i < len(chunks) - 1:
                        kind = "clause"
                    elif s_i < len(sents) - 1 or si < len(segments) - 1:
                        kind = "sent"
                    else:
                        kind = None
                    entries.append((speaker, ch, kind))
        parts, gaps = [], []
        for i, (speaker, ch, kind) in enumerate(entries):
            mp3p = os.path.join(td, "%03d.mp3" % i)
            wavp = os.path.join(td, "%03d.wav" % i)
            if speaker == "child":
                vname, rate, pitch = CHILD_VOICE
            else:
                vname, rate = VOICES[voice]
                pitch = "+0Hz"
            await _synth(ch, vname, rate, mp3p, pitch)
            _trim_wav(mp3p, wavp, sr)
            parts.append(wavp)
            gaps.append(gap_clause if kind == "clause" else gap_sent if kind == "sent" else None)
        tmp = path + ".part"
        _concat_mp3(parts, gaps, tmp, sr, "48k")
        if not os.path.isfile(tmp) or os.path.getsize(tmp) < 1000:
            raise RuntimeError("빈 음원")
        os.replace(tmp, path)
    finally:
        shutil.rmtree(td, ignore_errors=True)


async def speak(voice, path, text, segments=None):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if segments:
        if segments[0][0] in ("ko", "en"):
            await _speak_segments(voice, path, segments)
        else:
            await _speak_speaker_segments(voice, path, segments)
        return
    sentences = split_sentences(text)
    plan = [sentence_chunks(s) for s in sentences]
    flat = [c for chunks in plan for c in chunks]
    if len(flat) <= 1:
        # 문장·절 경계가 없는 짧은 음원은 기존과 똑같이 edge-tts 출력 그대로.
        tmp = path + ".part"
        vname, rate = VOICES[voice]
        await _synth(text, vname, rate, tmp)
        os.replace(tmp, path)
        return
    await _speak_sentences(voice, path, plan)


async def run_one(sem, voice, path, text, segments=None, tries=3):
    async with sem:
        for attempt in range(1, tries + 1):
            try:
                await speak(voice, path, text, segments)
                return True
            except Exception as e:  # noqa: BLE001
                if attempt == tries:
                    print("FAIL", os.path.relpath(path, ROOT), repr(e), file=sys.stderr)
                    return False
                await asyncio.sleep(1.2 * attempt)


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme")
    ap.add_argument("--voice", choices=list(VOICES))
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--write-catalog", action="store_true")
    ap.add_argument("--concurrency", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0, help="이번 실행에서 만들 최대 개수")
    ap.add_argument("--only-files", default=None,
                    help="이 파일들만 대상 — 경로 목록 파일 또는 쉼표로 묶은 상대경로")
    args = ap.parse_args()

    only = None
    if args.only_files:
        raw = args.only_files
        if os.path.isfile(raw):
            with open(raw, encoding="utf-8") as f:
                raw = f.read()
        only = set()
        for token in raw.replace(",", "\n").splitlines():
            token = token.strip()
            if token:
                only.add(os.path.normpath(token).replace(os.sep, "/"))

    catalog = load()
    todo = jobs(catalog, args.theme, args.voice)
    if only is not None:
        todo = [j for j in todo if relpath(j[1]) in only]
    pending = []
    skipped = 0
    for voice, path, text, segments in todo:
        if os.path.isfile(path) and os.path.getsize(path) > 1000 and not args.force:
            skipped += 1
            continue
        pending.append((voice, path, text, segments))
    if args.limit:
        pending = pending[: args.limit]

    sem = asyncio.Semaphore(max(1, args.concurrency))
    results = await asyncio.gather(*(run_one(sem, v, p, t, s) for v, p, t, s in pending))
    made = sum(1 for r in results if r)
    failed = len(results) - made
    print("made=%d skipped=%d failed=%d total=%d" % (made, skipped, failed, len(todo)))

    if args.write_catalog:
        write_catalog(catalog)


def relpath(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def write_catalog(catalog):
    def audio(tid, v, name):
        return rel("themes", tid, "audio", v, name)

    for theme in catalog["themes"]:
        tid = theme["id"]
        if (theme.get("intro") or []) and any(theme.get("intro")):
            theme["introAudio"] = {v: audio(tid, v, "intro.mp3") for v in VOICES}
        if (theme.get("ending") or "").strip():
            theme["endingAudio"] = {v: audio(tid, v, "ending.mp3") for v in VOICES}
        for pi, page in enumerate(theme["pages"], 1):
            if " ".join(page.get("story") or []).strip():
                page["audio"] = {v: audio(tid, v, "p%d.mp3" % pi) for v in VOICES}
            if (page.get("congrats") or "").strip():
                page["congratsAudio"] = {v: audio(tid, v, "p%d_congrats.mp3" % pi) for v in VOICES}
            for item in page.get("items") or []:
                if (item.get("line") or "").strip():
                    item["audio"] = {
                        v: audio(tid, v, "p%d_%s.mp3" % (pi, item["key"])) for v in VOICES
                    }
                if (item.get("hint") or "").strip():
                    item["hintAudio"] = {
                        v: audio(tid, v, "p%d_%s_hint.mp3" % (pi, item["key"])) for v in VOICES
                    }
        # 💕 연애 추리(match) v2.0.13 — 3·4단계 대사 음원 경로
        for pr in theme.get("matchPairs") or []:
            if (pr.get("line") or "").strip() and pr.get("id"):
                pr["audio"] = {v: audio(tid, v, "m3_%s.mp3" % pr["id"]) for v in VOICES}
        for lk in theme.get("matchLinks") or []:
            if (lk.get("line") or "").strip() and lk.get("from"):
                lk["audio"] = {v: audio(tid, v, "m4_%s.mp3" % lk["from"]) for v in VOICES}
        for ci, cp in enumerate(theme.get("matchCouples") or []):
            if (cp.get("line") or "").strip():
                cp["audio"] = {v: audio(tid, v, "couple_%d.mp3" % (ci + 1)) for v in VOICES}
        for mk, mv in (theme.get("matchAudio") or {}).items():
            if isinstance(mv, dict) and (mv.get("line") or "").strip():
                mv["audio"] = {v: audio(tid, v, "%s.mp3" % _snake(mk)) for v in VOICES}
        # 🔍 CSI 해설·용의자 오답 음원 (v1.0.15)
        case = theme.get("case") or {}
        suspects = [s for s in (case.get("suspects") or []) if isinstance(s, dict)]
        if suspects:
            culprit = next((s for s in suspects if s.get("id") == case.get("culprit")), None) \
                or next((s for s in suspects if s.get("right")), None)
            lead = (case.get("lead") or "").strip()
            if lead and culprit:
                case["leadAudio"] = {v: audio(tid, v, "case_lead.mp3") for v in VOICES}
            for s in suspects:
                sid = str(s.get("id") or "")
                if sid and (s.get("wrong") or "").strip():
                    s["wrongAudio"] = {v: audio(tid, v, "case_wrong_%s.mp3" % sid) for v in VOICES}
    with open(CATALOG, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("catalog.json audio 필드 갱신")


if __name__ == "__main__":
    asyncio.run(main())
