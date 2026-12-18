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
  python3 make_audio.py --write-catalog # catalog.json 의 audio 필드까지 갱신
"""
import argparse
import asyncio
import json
import os
import sys

import edge_tts

VOICES = {
    "f": ("ko-KR-SunHiNeural", "-4%"),
    "m": ("ko-KR-InJoonNeural", "-4%"),
}

ROOT = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(ROOT, "catalog.json")


def load():
    with open(CATALOG, encoding="utf-8") as f:
        return json.load(f)


def rel(*parts):
    return "/".join(parts)


def jobs(catalog, theme_filter=None, voice_filter=None):
    """(voice, out_path, text) 목록."""
    out = []
    for theme in catalog["themes"]:
        tid = theme["id"]
        if theme_filter and tid != theme_filter:
            continue
        intro = " ".join(theme.get("intro") or []).strip()
        ending = (theme.get("ending") or "").strip()
        for v in VOICES:
            if voice_filter and v != voice_filter:
                continue
            base = rel("themes", tid, "audio", v)
            if intro:
                out.append((v, os.path.join(ROOT, base, "intro.mp3"), intro))
            if ending:
                out.append((v, os.path.join(ROOT, base, "ending.mp3"), ending))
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
                    out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "case_lead.mp3"), text))
            for s in suspects:
                wrong = (s.get("wrong") or "").strip()
                sid = str(s.get("id") or "")
                if not wrong or not sid:
                    continue
                for v in VOICES:
                    if voice_filter and v != voice_filter:
                        continue
                    out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "case_wrong_%s.mp3" % sid), wrong))
        for pi, page in enumerate(theme["pages"], 1):
            story = " ".join(page.get("story") or []).strip()
            congrats = (page.get("congrats") or "").strip()
            for v in VOICES:
                if voice_filter and v != voice_filter:
                    continue
                base = rel("themes", tid, "audio", v)
                if story:
                    out.append((v, os.path.join(ROOT, base, "p%d.mp3" % pi), story))
                if congrats:
                    out.append((v, os.path.join(ROOT, base, "p%d_congrats.mp3" % pi), congrats))
            for item in page.get("items") or []:
                line = (item.get("line") or "").strip()
                hint = (item.get("hint") or "").strip()
                for v in VOICES:
                    if voice_filter and v != voice_filter:
                        continue
                    base = rel("themes", tid, "audio", v)
                    if line:
                        out.append((v, os.path.join(ROOT, base, "p%d_%s.mp3" % (pi, item["key"])), line))
                    if hint:
                        out.append((v, os.path.join(ROOT, base, "p%d_%s_hint.mp3" % (pi, item["key"])), hint))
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
                out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "m3_%s.mp3" % pid), line))
        for lk in theme.get("matchLinks") or []:
            line = (lk.get("line") or "").strip()
            fid = str(lk.get("from") or "").strip()
            if not line or not fid:
                continue
            for v in VOICES:
                if voice_filter and v != voice_filter:
                    continue
                out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "m4_%s.mp3" % fid), line))
        for ci, cp in enumerate(theme.get("matchCouples") or []):
            line = (cp.get("line") or "").strip()
            if not line:
                continue
            for v in VOICES:
                if voice_filter and v != voice_filter:
                    continue
                out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "couple_%d.mp3" % (ci + 1)), line))
        for mk, mv in (theme.get("matchAudio") or {}).items():
            line = ((mv.get("line") if isinstance(mv, dict) else str(mv)) or "").strip()
            if not line:
                continue
            for v in VOICES:
                if voice_filter and v != voice_filter:
                    continue
                out.append((v, os.path.join(ROOT, rel("themes", tid, "audio", v), "%s.mp3" % _snake(mk)), line))
    return out


def _snake(s):
    """p3Intro → p3_intro (공통 대사 음원 파일 이름)."""
    out = []
    for i, ch in enumerate(str(s)):
        if ch.isupper() and i > 0:
            out.append("_")
        out.append(ch.lower())
    return "".join(out)


async def speak(voice, path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".part"
    c = edge_tts.Communicate(text, VOICES[voice][0], rate=VOICES[voice][1])
    await c.save(tmp)
    if not os.path.isfile(tmp) or os.path.getsize(tmp) < 1000:
        raise RuntimeError("빈 음원")
    os.replace(tmp, path)


async def run_one(sem, voice, path, text, tries=3):
    async with sem:
        for attempt in range(1, tries + 1):
            try:
                await speak(voice, path, text)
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
    args = ap.parse_args()

    catalog = load()
    todo = jobs(catalog, args.theme, args.voice)
    pending = []
    skipped = 0
    for voice, path, text in todo:
        if os.path.isfile(path) and os.path.getsize(path) > 1000 and not args.force:
            skipped += 1
            continue
        pending.append((voice, path, text))
    if args.limit:
        pending = pending[: args.limit]

    sem = asyncio.Semaphore(max(1, args.concurrency))
    results = await asyncio.gather(*(run_one(sem, v, p, t) for v, p, t in pending))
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
