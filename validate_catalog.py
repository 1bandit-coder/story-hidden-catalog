#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""catalog.json 이 앱(스토리 숨은그림 v1.0.1)이 읽을 수 있는 형식인지 검사한다.

    python3 validate_catalog.py            # catalog.json + 그림 파일까지 확인
    python3 validate_catalog.py 경로.json

새 이야기를 올리기 전에 한 번 돌리면, 앱이 조용히 버릴 부분을 미리 잡아 준다.
종료 코드 0 = 통과, 1 = 고칠 곳 있음.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
ID = re.compile(r"^[a-z0-9][a-z0-9_]{1,31}$")
IMAGE = re.compile(r"^[A-Za-z0-9_-][A-Za-z0-9_./-]{0,120}\.(jpg|jpeg|png|webp)$")
AUDIO = re.compile(r"^[A-Za-z0-9_-][A-Za-z0-9_./-]{0,140}\.(mp3|m4a|ogg)$")
VIDEO = re.compile(r"^[A-Za-z0-9_-][A-Za-z0-9_./-]{0,120}\.(mp4|m4v|webm)$")
# 드래그 적중 연출 이름 — 앱(v2.0.2)이 아는 값만 쓴다. 모르는 값은 앱이 그냥 무시한다.
IMPACTS = ("cannon",)
# v2.0.5 — 드래그 착지 연출 구분자. battle=포격 불꽃, move=포격 없이 별가루·물결 착지.
FX = ("battle", "move")
ACCENT = re.compile(r"^#[0-9a-fA-F]{6}$")
# 카탈로그 테마 상한 — 앱 ThemeCatalog.MAX_THEMES 와 같은 값(2026-12-23: 40 → 100 → 9999).
MAX_THEMES = 9999


VOICES = ("f", "m")


def is_mp3_bytes(head: bytes) -> bool:
    """MP3 파일 머리 — ID3 태그 또는 MPEG 오디오 프레임 동기(0xFF 0xEx)."""
    if head[:3] == b"ID3":
        return True
    return len(head) >= 2 and head[0] == 0xFF and (head[1] & 0xE0) == 0xE0


def check_audio(v, where, problems, notes, required=False):
    """성우 음원 { f, m } — 경로 규칙과 파일 존재를 본다(없으면 앱은 TTS 로 넘어간다).

    v2.0.19(재발 방지) — required=True 면 그 자리에 f·m 두 성우 음원이 **반드시** 있어야 한다:
      · audio/hintAudio 필드가 없거나 한쪽 성우가 빠지면 문제
      · 파일이 없거나 너무 작거나(1KB 미만) MP3 헤더가 아니면 문제(참고가 아니라 고칠 곳)
      · 남성(m) 음원이 없으면 앱이 조용히 넘어가고, 여성(f) 음원이 없거나 재생에 실패하면
        시스템 TTS(기계음)로 떨어지므로 두 성우 모두 실제 파일이 있어야 한다.
    """
    if v is None:
        if required:
            problems.append(f"{where}: 성우 음원이 없습니다 — \"f\"·\"m\" 두 성우의 mp3 가 모두 있어야 합니다(없으면 앱이 TTS/무음으로 떨어진다)")
        return
    if not isinstance(v, dict):
        problems.append(f"{where}: audio 는 {{ \"f\": …, \"m\": … }} 객체여야 합니다")
        return
    if required:
        for voice in VOICES:
            if not v.get(voice):
                problems.append(f"{where}: {voice} 성우 음원이 빠졌습니다 — 두 성우(f·m) mp3 가 모두 있어야 합니다")
    seen_paths = {}
    for voice, rel in v.items():
        if voice not in VOICES:
            problems.append(f"{where}: audio 의 키는 f/m 만 됩니다 ({voice!r})")
            continue
        rel = str(rel)
        if not AUDIO.match(rel) or rel.startswith("/") or ".." in rel:
            problems.append(f"{where}: {voice} 음원 경로가 잘못되었습니다 ({rel!r})")
            continue
        if rel in seen_paths:
            problems.append(f"{where}: {voice} 음원이 {seen_paths[rel]} 성우와 같은 파일입니다 — 성우별로 다른 파일이어야 합니다 ({rel})")
        seen_paths[rel] = voice
        f = ROOT / rel
        if not f.is_file():
            if required:
                problems.append(f"{where}: {voice} 음원 파일이 없습니다 — {rel}")
            else:
                notes.append(f"{where}: {voice} 음원 파일이 아직 없습니다 — {rel}")
        elif f.stat().st_size < 1000:
            problems.append(f"{where}: {voice} 음원이 너무 작습니다 — {rel} ({f.stat().st_size}B)")
        elif f.suffix.lower() == ".mp3":
            try:
                with open(f, "rb") as fh:
                    head = fh.read(4)
            except OSError:
                head = b""
            if not is_mp3_bytes(head):
                problems.append(f"{where}: {voice} 음원이 MP3 파일이 아닙니다 — {rel}")


def check_drag_target(v, where, problems):
    """드래그 미션(v2.0) — 선택 항목. 있으면 소품을 찾은 뒤 그림 위 목표 지점으로 끌어다 놓는다.

    { "x": 0~100, "y": 0~100, "r": 0.5~30, "label": 30자 이내, "impact": "cannon", "fx": "battle"|"move" }
    — 좌표는 소품 x·y 와 같은 방식(그림 폭·높이 %).
    없으면 예전처럼 한 번 눌러 찾기만 한다(기존 15편 영향 없음).
    """
    if v is None:
        return
    if not isinstance(v, dict):
        problems.append(f"{where}: dragTarget 은 {{ x, y, r, label }} 객체여야 합니다")
        return
    for c in ("x", "y"):
        n = v.get(c)
        if not isinstance(n, (int, float)) or isinstance(n, bool) or not (0 <= n <= 100):
            problems.append(f"{where}: dragTarget.{c} 는 0~100 이어야 합니다 ({n!r})")
    rr = v.get("r")
    if not isinstance(rr, (int, float)) or isinstance(rr, bool) or not (0.5 <= rr <= 30):
        problems.append(f"{where}: dragTarget.r 은 0.5~30 이어야 합니다 ({rr!r})")
    label = v.get("label")
    if label is not None:
        if not isinstance(label, str) or not label.strip():
            problems.append(f"{where}: dragTarget.label 은 비어 있지 않은 글이어야 합니다")
        elif len(label) > 30:
            problems.append(f"{where}: dragTarget.label 은 30자까지입니다 ({len(label)})")
    impact = v.get("impact")
    if impact is not None:
        # v2.0.2 — 드래그 목표에 놓았을 때의 연출. 지금은 "cannon"(포격·폭발·물기둥·화면 흔들림) 하나.
        if not isinstance(impact, str) or not impact.strip():
            problems.append(f"{where}: dragTarget.impact 는 비어 있지 않은 글이어야 합니다")
        elif impact not in IMPACTS:
            problems.append(f"{where}: dragTarget.impact 는 {', '.join(IMPACTS)} 중 하나여야 합니다 ({impact!r})")
    fx = v.get("fx")
    if fx is not None:
        # v2.0.5 — 착지 연출 구분자: "battle"(포격) / "move"(별가루·물결 착지).
        if not isinstance(fx, str) or not fx.strip():
            problems.append(f"{where}: dragTarget.fx 는 비어 있지 않은 글이어야 합니다")
        elif fx not in FX:
            problems.append(f"{where}: dragTarget.fx 는 {', '.join(FX)} 중 하나여야 합니다 ({fx!r})")
    extra = [k for k in v if k not in ("x", "y", "r", "label", "impact", "fx")]
    if extra:
        problems.append(f"{where}: dragTarget 에 모르는 항목이 있습니다 ({', '.join(extra)})")


def check_drag_image(v, where, tid, problems, notes):
    """드래그 전용 누끼(dragImage) — 선택 항목. 소품을 끌 때 원본 쪽에서 (x, y, r) 원형으로 자르는 대신
    이 투명 PNG(RGBA)를 그대로 끈다. 받침·접시·그릇을 뺀 알맹이만 담는다.

    카탈로그 기준 상대 경로(`themes/<id>/drag/<key>.png`). 없으면 앱이 예전처럼 원형 크롭으로 끈다.
    """
    if v is None or v == "":
        return
    rel = str(v)
    if not IMAGE.match(rel) or rel.startswith("/") or ".." in rel:
        problems.append(f"{where}: dragImage 경로가 잘못되었습니다 ({rel!r})")
        return
    if not rel.startswith(f"themes/{tid}/"):
        notes.append(f"{where}: dragImage 가 themes/{tid}/ 밖에 있습니다 ({rel})")
    f = ROOT / rel
    if not f.is_file():
        problems.append(f"{where}: dragImage 파일이 없습니다 — {rel}")
    elif f.stat().st_size == 0:
        problems.append(f"{where}: dragImage 파일이 비어 있습니다 — {rel}")


def check_drag_order(v, where, problems):
    """드래그 차례(v2.0.1) — 선택 항목. 같은 쪽에서 1부터 차례대로 시작한다.

    앞 차례(dragOrder 가 더 작은 소품)를 끝내기 전에는 이 소품을 찾을 수 없다(앱이 흔들며 안내).
    없으면 차례 없이 지금처럼 찾는다.
    """
    if v is None:
        return
    if isinstance(v, bool) or not isinstance(v, int) or not (1 <= v <= 99):
        problems.append(f"{where}: dragOrder 는 1~99 사이 정수여야 합니다 ({v!r})")


def check_timer(p, where, problems):
    """요리 타이머(v2.0.1) — 쪽의 `timerSeconds`(1~3600초) · `timerLabel`(30자까지).

    둘은 함께 쓴다(초만 있으면 버튼이 `⏱️ 0:30` 으로 뜨고 이름은 비어 있게 된다).
    없으면 그 쪽에는 타이머 버튼이 없다.
    """
    sec = p.get("timerSeconds")
    label = p.get("timerLabel")
    if sec is None and label is None:
        return
    if sec is None:
        problems.append(f"{where}: timerLabel 만 있고 timerSeconds 가 없습니다")
    elif isinstance(sec, bool) or not isinstance(sec, int) or not (1 <= sec <= 3600):
        problems.append(f"{where}: timerSeconds 는 1~3600 사이 정수(초)여야 합니다 ({sec!r})")
    if label is not None:
        if not isinstance(label, str) or not label.strip():
            problems.append(f"{where}: timerLabel 은 비어 있지 않은 글이어야 합니다")
        elif len(label) > 30:
            problems.append(f"{where}: timerLabel 은 30자까지입니다 ({len(label)})")


def check_ending_video(v, where, problems, notes):
    """완독 화면 엔딩 영상(v2.0.2) — 선택 항목. 없으면 지금처럼 글·낭독으로 끝난다.

    카탈로그 기준 상대 경로(`themes/<id>/ending.mp4`) 또는 https 주소.
    웹뷰가 그대로 재생하므로 형식·파일 존재를 꼭 보고, 3MB 를 넘으면 '참고'로 알린다.
    """
    if v is None or v == "":
        return
    rel = str(v)
    if rel.startswith("https://"):
        return
    if not VIDEO.match(rel) or rel.startswith("/") or ".." in rel:
        problems.append(f"{where}: endingVideo 경로가 잘못되었습니다 ({rel!r})")
        return
    f = ROOT / rel
    if not f.is_file():
        problems.append(f"{where}: endingVideo 파일이 없습니다 — {rel}")
    elif f.stat().st_size < 10000:
        problems.append(f"{where}: endingVideo 가 너무 작습니다 — {rel}")
    elif f.stat().st_size > 3 * 1024 * 1024:
        notes.append(f"{where}: endingVideo 가 3MB 를 넘습니다 — {rel} (모바일 스트리밍에 무겁습니다)")


def check_clean_bg(v, where, tid, problems, notes):
    """무소품 배경 cleanBg(v2.0.7) — 선택 항목. 드래그한 소품이 떠난 원래 자리를 이 그림으로 덮어 지운다.

    카탈로그 기준 상대 경로(`themes/<id>/p<n>_bg.jpg`) 또는 https 주소.
    크기는 같은 쪽 `image` 와 같은 1280×853 이어야 픽셀이 어긋나지 않는다(그래서 파일 존재를 꼭 본다).
    없으면 앱이 예전처럼 주변 픽셀을 보간해 지운다.
    """
    if v is None or v == "":
        return
    rel = str(v)
    if rel.startswith("https://"):
        return
    if not IMAGE.match(rel) or rel.startswith("/") or ".." in rel:
        problems.append(f"{where}: cleanBg 경로가 잘못되었습니다 ({rel!r})")
        return
    if not rel.startswith(f"themes/{tid}/"):
        notes.append(f"{where}: cleanBg 가 themes/{tid}/ 밖에 있습니다 ({rel})")
    f = ROOT / rel
    if not f.is_file():
        problems.append(f"{where}: cleanBg 파일이 없습니다 — {rel}")
    elif f.stat().st_size == 0:
        problems.append(f"{where}: cleanBg 파일이 비어 있습니다 — {rel}")


def check_bgm(v, where, problems, notes):
    """작품별 BGM mp3 — 없으면 BGM 없이 읽으므로 '참고'로만 알린다. 형식·파일 존재는 꼭 본다."""
    if v is None or v == "":
        return
    rel = str(v)
    if not AUDIO.match(rel) or rel.startswith("/") or ".." in rel:
        problems.append(f"{where}: bgm 경로가 잘못되었습니다 ({rel!r})")
        return
    f = ROOT / rel
    if not f.is_file():
        notes.append(f"{where}: bgm 파일이 아직 없습니다 — {rel}")
    elif f.stat().st_size < 1000:
        problems.append(f"{where}: bgm 파일이 너무 작습니다 — {rel}")
    elif f.stat().st_size > 4 * 1024 * 1024:
        notes.append(f"{where}: bgm 이 4MB 를 넘습니다 — {rel} (모바일 스트리밍에 무겁습니다)")


def _check_match_sprite(v, where, tid, problems):
    """v2.0.13 — 종이 인형 캐릭터 그림(matchChars[].sprite). 상대 경로 또는 https."""
    if v is None or v == "":
        return
    rel = str(v)
    if rel.startswith("https://"):
        return
    if not IMAGE.match(rel) or rel.startswith("/") or ".." in rel:
        problems.append(f"{where}: sprite 경로가 잘못되었습니다 ({rel!r})")
        return
    if not rel.startswith(f"themes/{tid}/"):
        problems.append(f"{where}: sprite 가 themes/{tid}/ 밖에 있습니다 ({rel})")
        return
    f = ROOT / rel
    if not f.is_file():
        problems.append(f"{where}: sprite 파일이 없습니다 — {rel}")
    elif f.stat().st_size < 500:
        problems.append(f"{where}: sprite 파일이 너무 작습니다 — {rel}")


MATCH_AUDIO_KEYS = ("p3Intro", "p3Wrong", "p3Done", "p4Intro", "p4Wrong")


def check_match(t, where, problems, notes):
    """💕 연애 추리 모드(mode: \"match\") — v2.0.12 ~ v2.0.14.

    v2.0.14 (말풍선 복선 · 펼침면 직접 짝짓기 · 정원 무대 《나는 솔로》 종이 인형)
      · 소품 `whisper`(플로팅 배지)는 없앴다 — 복선은 소품의 `line`(말풍선 대사) 안에 녹인다.
        (옛 카탈로그의 whisper 가 남아 있으면 120자 제한만 본다)
      · `matchChars`[8]   — { id, name, item, role?, emoji?, sprite?, gender?("f"|"m") } 8명의 주인
      · `matchPairs`[4]    — 3단계: 1쪽 소품 → 2쪽 소품 (화살표) { id, left, right, line?, audio? }
      · `matchLinks`[4]    — 2쪽 주인 → 1쪽 소품 (화살표) { from, item, line?, audio? } — 4단계 짝짓기 단서
      · `matchCouples`[1..2] — 서로를 향한 진짜 한 커플 { ids: [a, b], line?, audio? }
      · `matchAudio`       — 3·4단계 공통 안내 { 키: { line, audio } } (모두 성우 mp3)
    옛 v2.0.12 형식(`matchPeople`)만 있는 책도 그대로 통과시킨다(하위 호환).
    """
    pairs = t.get("matchPairs")
    chars = t.get("matchChars")
    links = t.get("matchLinks")
    couples = t.get("matchCouples")
    maudio = t.get("matchAudio")
    people = t.get("matchPeople")
    mode = str(t.get("mode") or "").strip().lower()
    has_any = pairs or chars or links or couples or maudio or people
    if mode != "match" and has_any:
        problems.append(f"{where}: mode 가 match 가 아닌데 matchPairs/matchChars 등이 있습니다")
    if mode != "match":
        # match 가 아니어도 whisper 길이는 본다.
        for p in t.get("pages") or []:
            for it in p.get("items") or []:
                if isinstance(it, dict) and it.get("whisper") is not None:
                    w = it.get("whisper")
                    if len(str(w)) > 120:
                        problems.append(f"{where}: 소품 {it.get('key')} whisper 는 120자까지입니다")
        return

    keys = set()
    page_of = {}
    for pi, p in enumerate(t.get("pages") or []):
        for it in p.get("items") or []:
            if isinstance(it, dict) and it.get("key"):
                keys.add(str(it["key"]))
                page_of[str(it["key"])] = pi

    # 플로팅 복선(whisper) — 선택, 120자까지
    for p in t.get("pages") or []:
        for it in p.get("items") or []:
            if not isinstance(it, dict):
                continue
            w = it.get("whisper")
            if w is None:
                continue
            if not isinstance(w, str) or not w.strip():
                problems.append(f"{where}: 소품 {it.get('key')} whisper 가 비어 있습니다")
            elif len(w) > 120:
                problems.append(f"{where}: 소품 {it.get('key')} whisper 는 120자까지입니다 ({len(w)})")

    # ---------- 3단계 소품 화살표: matchPairs ----------
    if not isinstance(pairs, list) or not (1 <= len(pairs) <= 8):
        problems.append(f"{where}: matchPairs 는 1~8쌍의 배열이어야 합니다 ({pairs!r})")
        pairs = []
    seen_ids, lefts, rights = set(), set(), set()
    for i, pr in enumerate(pairs):
        pw = f"{where} matchPairs[{i}]"
        if not isinstance(pr, dict):
            problems.append(f"{pw}: 객체여야 합니다")
            continue
        extra = [k for k in pr if k not in ("id", "left", "right", "line", "audio")]
        if extra:
            problems.append(f"{pw}: 모르는 항목이 있습니다 ({', '.join(extra)})")
        pid = str(pr.get("id") or "")
        if not ID.match(pid):
            problems.append(f"{pw}: id 형식이 잘못되었습니다 ({pid!r})")
        elif pid in seen_ids:
            problems.append(f"{pw}: id 가 중복입니다 ({pid})")
        seen_ids.add(pid)
        for side in ("left", "right"):
            k = str(pr.get(side) or "")
            if k not in keys:
                problems.append(f"{pw}: {side} 소품 key 가 이 책 쪽에 없습니다 ({k!r})")
            if side == "left":
                if k in lefts:
                    problems.append(f"{pw}: left 소품이 다른 쌍에 또 있습니다 ({k})")
                lefts.add(k)
            else:
                if k in rights:
                    problems.append(f"{pw}: right 소품이 다른 쌍에 또 있습니다 ({k})")
                rights.add(k)
        if pr.get("left") and pr.get("left") == pr.get("right"):
            problems.append(f"{pw}: left 와 right 가 같은 소품입니다 ({pr.get('left')})")
        if pr.get("line") is not None and len(str(pr.get("line"))) > 200:
            problems.append(f"{pw}: line 은 200자까지입니다")
        check_audio(pr.get("audio"), pw + " 성우", problems, notes)

    # ---------- 옛 v2.0.12 형식(matchPeople 만 있는 책) — 하위 호환 ----------
    if chars is None and people is not None:
        if not isinstance(people, list) or not (1 <= len(people) <= 8):
            problems.append(f"{where}: matchPeople 는 1~8쌍의 배열이어야 합니다")
            return
        pids = []
        for i, mp in enumerate(people):
            pw = f"{where} matchPeople[{i}]"
            if not isinstance(mp, dict):
                problems.append(f"{pw}: 객체여야 합니다")
                continue
            extra = [k for k in mp if k not in ("id", "left", "right", "line")]
            if extra:
                problems.append(f"{pw}: 모르는 항목이 있습니다 ({', '.join(extra)})")
            pid = str(mp.get("id") or "")
            if not ID.match(pid):
                problems.append(f"{pw}: id 형식이 잘못되었습니다 ({pid!r})")
            elif pid in pids:
                problems.append(f"{pw}: id 가 중복입니다 ({pid})")
            pids.append(pid)
            for side in ("left", "right"):
                who = mp.get(side)
                if not isinstance(who, dict):
                    problems.append(f"{pw}: {side} 는 {{ name, emoji }} 객체여야 합니다")
                    continue
                if not str(who.get("name") or "").strip():
                    problems.append(f"{pw}: {side}.name 이 없습니다")
                elif len(str(who.get("name"))) > 24:
                    problems.append(f"{pw}: {side}.name 은 24자까지입니다")
                if who.get("emoji") is not None and not isinstance(who.get("emoji"), str):
                    problems.append(f"{pw}: {side}.emoji 는 글이어야 합니다")
            if mp.get("line") is not None and len(str(mp.get("line"))) > 200:
                problems.append(f"{pw}: line 은 200자까지입니다")
        missing = [p for p in seen_ids if p not in pids]
        if missing:
            problems.append(f"{where}: matchPeople 에 빠진 짝이 있습니다 ({', '.join(sorted(missing))})")
        return

    # ---------- v2.0.13: 8명의 주인(matchChars) ----------
    if chars is None:
        problems.append(f"{where}: mode match 인데 matchChars(8명의 주인)가 없습니다")
        return
    if not isinstance(chars, list) or not (2 <= len(chars) <= 8):
        problems.append(f"{where}: matchChars 는 2~8명의 배열이어야 합니다")
        return
    char_ids, char_items = [], {}
    for i, ch in enumerate(chars):
        cw = f"{where} matchChars[{i}]"
        if not isinstance(ch, dict):
            problems.append(f"{cw}: 객체여야 합니다")
            continue
        extra = [k for k in ch if k not in ("id", "name", "item", "role", "emoji", "sprite", "gender")]
        if extra:
            problems.append(f"{cw}: 모르는 항목이 있습니다 ({', '.join(extra)})")
        cid = str(ch.get("id") or "")
        if not ID.match(cid):
            problems.append(f"{cw}: id 형식이 잘못되었습니다 ({cid!r})")
        elif cid in char_ids:
            problems.append(f"{cw}: id 가 중복입니다 ({cid})")
        char_ids.append(cid)
        nm = str(ch.get("name") or "").strip()
        if not nm:
            problems.append(f"{cw}: name 이 없습니다")
        elif len(nm) > 24:
            problems.append(f"{cw}: name 은 24자까지입니다")
        itk = str(ch.get("item") or "")
        if itk not in keys:
            problems.append(f"{cw}: item 소품 key 가 이 책 쪽에 없습니다 ({itk!r})")
        elif itk in char_items:
            problems.append(f"{cw}: item 소품이 다른 주인에게도 있습니다 ({itk})")
        else:
            char_items[itk] = cid
        if ch.get("role") is not None and len(str(ch.get("role"))) > 30:
            problems.append(f"{cw}: role 은 30자까지입니다")
        if ch.get("emoji") is not None and not isinstance(ch.get("emoji"), str):
            problems.append(f"{cw}: emoji 는 글이어야 합니다")
        if ch.get("gender") is not None and str(ch.get("gender")) not in ("f", "m"):
            problems.append(f"{cw}: gender 는 \"f\" 또는 \"m\" 이어야 합니다 ({ch.get('gender')!r})")
        _check_match_sprite(ch.get("sprite"), cw, where, problems)

    # ---------- v2.0.13: 4단계 사람→소품 화살표(matchLinks) ----------
    if links is None:
        problems.append(f"{where}: mode match 인데 matchLinks(4단계 화살표)가 없습니다")
        links = []
    elif not isinstance(links, list) or not (1 <= len(links) <= 8):
        problems.append(f"{where}: matchLinks 는 1~8개의 배열이어야 합니다")
        links = []
    froms, litems = set(), set()
    for i, lk in enumerate(links):
        lw = f"{where} matchLinks[{i}]"
        if not isinstance(lk, dict):
            problems.append(f"{lw}: 객체여야 합니다")
            continue
        extra = [k for k in lk if k not in ("from", "item", "line", "audio")]
        if extra:
            problems.append(f"{lw}: 모르는 항목이 있습니다 ({', '.join(extra)})")
        fr = str(lk.get("from") or "")
        if fr not in char_ids:
            problems.append(f"{lw}: from 이 matchChars 에 없습니다 ({fr!r})")
        elif fr in froms:
            problems.append(f"{lw}: from 이 다른 링크에 또 있습니다 ({fr})")
        froms.add(fr)
        itk = str(lk.get("item") or "")
        if itk not in keys:
            problems.append(f"{lw}: item 소품 key 가 이 책 쪽에 없습니다 ({itk!r})")
        elif itk in litems:
            problems.append(f"{lw}: item 이 다른 링크에 또 있습니다 ({itk})")
        litems.add(itk)
        if lk.get("line") is not None and len(str(lk.get("line"))) > 200:
            problems.append(f"{lw}: line 은 200자까지입니다")
        check_audio(lk.get("audio"), lw + " 성우", problems, notes)

    # ---------- v2.0.13: 진짜 한 커플(matchCouples) + 화살표 정합성 ----------
    if couples is None:
        problems.append(f"{where}: mode match 인데 matchCouples(진짜 한 커플)가 없습니다")
        couples = []
    elif not isinstance(couples, list) or not (1 <= len(couples) <= 2):
        problems.append(f"{where}: matchCouples 는 1~2쌍의 배열이어야 합니다")
        couples = []
    # item→주인, 그리고 소품 화살표를 사람 사이 화살표로 바꾼다.
    arrow = {}
    for pr in pairs:
        if not isinstance(pr, dict):
            continue
        a, b = char_items.get(str(pr.get("left") or "")), char_items.get(str(pr.get("right") or ""))
        if a and b:
            arrow[a] = b
    for lk in links:
        if not isinstance(lk, dict):
            continue
        a, b = str(lk.get("from") or ""), char_items.get(str(lk.get("item") or ""))
        if a and b:
            arrow[a] = b
    mutual = {frozenset((a, b)) for a, b in arrow.items() if b != a and arrow.get(b) == a}
    declared = set()
    for i, cp in enumerate(couples):
        cw = f"{where} matchCouples[{i}]"
        if not isinstance(cp, dict):
            problems.append(f"{cw}: 객체여야 합니다")
            continue
        extra = [k for k in cp if k not in ("ids", "line", "audio")]
        if extra:
            problems.append(f"{cw}: 모르는 항목이 있습니다 ({', '.join(extra)})")
        ids = cp.get("ids")
        if not (isinstance(ids, list) and len(ids) == 2 and all(isinstance(x, str) for x in ids)):
            problems.append(f"{cw}: ids 는 두 사람의 id 배열이어야 합니다")
        else:
            a, b = ids[0], ids[1]
            if a == b:
                problems.append(f"{cw}: ids 가 같은 사람입니다 ({a})")
            for x in (a, b):
                if x not in char_ids:
                    problems.append(f"{cw}: ids 의 {x!r} 가 matchChars 에 없습니다")
            if a != b and a in char_ids and b in char_ids:
                declared.add(frozenset((a, b)))
        if not str(cp.get("line") or "").strip():
            problems.append(f"{cw}: line 이 없습니다")
        elif len(str(cp.get("line"))) > 240:
            problems.append(f"{cw}: line 은 240자까지입니다")
        check_audio(cp.get("audio"), cw + " 성우", problems, notes)
    if declared != mutual:
        problems.append(
            f"{where}: matchCouples {sorted(sorted(x) for x in declared)} 가 화살표상 서로를 향한 짝 "
            f"{sorted(sorted(x) for x in mutual)} 와 다릅니다"
        )

    # ---------- v2.0.13: 3·4단계 공통 대사(matchAudio) ----------
    if maudio is not None:
        if not isinstance(maudio, dict):
            problems.append(f"{where}: matchAudio 는 객체여야 합니다")
        else:
            for mk, mv in maudio.items():
                mw = f"{where} matchAudio.{mk}"
                if mk not in MATCH_AUDIO_KEYS:
                    problems.append(f"{mw}: 모르는 키입니다 (허용: {', '.join(MATCH_AUDIO_KEYS)})")
                if not isinstance(mv, dict):
                    problems.append(f"{mw}: {{ line, audio }} 객체여야 합니다")
                    continue
                extra = [k for k in mv if k not in ("line", "audio")]
                if extra:
                    problems.append(f"{mw}: 모르는 항목이 있습니다 ({', '.join(extra)})")
                if not str(mv.get("line") or "").strip():
                    problems.append(f"{mw}: line 이 없습니다")
                elif len(str(mv.get("line"))) > 200:
                    problems.append(f"{mw}: line 은 200자까지입니다")
                check_audio(mv.get("audio"), mw + " 성우", problems, notes)


def check(path: pathlib.Path) -> int:
    problems = []
    notes = []
    data = json.loads(path.read_text(encoding="utf-8"))

    if data.get("schema", 1) != 1:
        problems.append(f"schema 는 1 이어야 합니다 (지금 {data.get('schema')})")
    themes = data.get("themes")
    if not isinstance(themes, list) or not themes:
        problems.append("themes 배열이 비어 있습니다")
        themes = []
    if len(themes) > MAX_THEMES:
        problems.append(f"테마가 {MAX_THEMES}편을 넘습니다 ({len(themes)})")

    seen_themes = set()
    total_items = 0
    for ti, t in enumerate(themes):
        where = f"themes[{ti}]"
        tid = str(t.get("id", ""))
        if not ID.match(tid):
            problems.append(f"{where}: id 형식이 잘못되었습니다 ({tid!r})")
            continue
        if tid in seen_themes:
            problems.append(f"{where}: id 가 중복입니다 ({tid})")
        seen_themes.add(tid)
        where = f"{tid}"
        if not str(t.get("title", "")).strip():
            problems.append(f"{where}: title 이 없습니다")
        if t.get("subtitle") and len(str(t["subtitle"])) > 120:
            problems.append(f"{where}: subtitle 이 120자를 넘습니다")
        if t.get("accent") and not ACCENT.match(str(t["accent"])):
            problems.append(f"{where}: accent 가 #rrggbb 형식이 아닙니다 ({t['accent']})")
        intro = t.get("intro") or []
        if len(intro) > 4:
            problems.append(f"{where}: intro 는 4줄까지입니다")
        if any(len(str(s)) > 200 for s in intro):
            problems.append(f"{where}: intro 문장이 200자를 넘습니다")
        if t.get("shelf") is not None and len(str(t["shelf"])) > 20:
            problems.append(f"{where}: shelf(책꽂이 이름)는 20자까지입니다")
        if t.get("disabled") not in (None, True, False):
            problems.append(f"{where}: disabled 는 true/false 여야 합니다 ({t.get('disabled')!r})")
        if t.get("disabled") and len(str(t.get("disabledReason", ""))) > 200:
            problems.append(f"{where}: disabledReason 은 200자까지입니다")

        # 작품별 배경음악(BGM) — 책을 펼치면 잔잔히 깔리고, 성우 낭독 중에는 앱이 볼륨을 낮춘다.
        check_bgm(t.get("bgm"), where, problems, notes)

        # v2.0.12 — 💕 연애 짝짓기 모드(matchPairs·matchPeople).
        check_match(t, where, problems, notes)

        # 완독 화면 엔딩 영상 — 없으면 앱이 지금처럼 글과 낭독으로 마무리한다.
        check_ending_video(t.get("endingVideo"), where, problems, notes)

        # 책 소개(intro)·엔딩 성우 음원 — 없으면 앱이 TTS 로 읽으므로 두 성우 모두 있어야 한다(v2.0.19).
        check_audio(t.get("introAudio"), where + " 소개", problems, notes, required=True)
        check_audio(t.get("endingAudio"), where + " 엔딩", problems, notes, required=True)

        # 🔍 CSI 해설(lead)·용의자 오답(wrong) 성우 음원 — v1.0.15.
        case = t.get("case") or {}
        if isinstance(case, dict) and case.get("suspects"):
            check_audio(case.get("leadAudio"), where + " 사건 해설", problems, notes, required=True)
            for s in case.get("suspects") or []:
                if isinstance(s, dict):
                    # 오답 대사가 있는 용의자만 wrongAudio 가 필요하다(정답 용의자는 wrong 이 없다).
                    check_audio(s.get("wrongAudio"), where + " 용의자 %s 오답" % s.get("id", "?"), problems, notes,
                                required=bool(str(s.get("wrong", "")).strip()))

        pages = t.get("pages") or []
        if not (1 <= len(pages) <= 8):
            problems.append(f"{where}: pages 는 1~8쪽이어야 합니다 ({len(pages)})")
        covers = [t.get("cover")] if t.get("cover") else []
        for pi, p in enumerate(pages):
            pw = f"{where} 쪽{pi + 1}"
            img = str(p.get("image", ""))
            if not IMAGE.match(img) or img.startswith("/") or ".." in img:
                problems.append(f"{pw}: image 경로가 잘못되었습니다 ({img!r})")
            elif not img.startswith(f"themes/{tid}/"):
                notes.append(f"{pw}: 그림이 themes/{tid}/ 밖에 있습니다 ({img})")
            covers.append(img)
            aspect = p.get("aspect") or [1280, 853]
            if not (isinstance(aspect, list) and len(aspect) == 2 and all(isinstance(v, (int, float)) and v > 0 for v in aspect)):
                problems.append(f"{pw}: aspect 는 [가로, 세로] 여야 합니다 ({aspect})")
            story = p.get("story") or []
            if len(story) > 5 or any(len(str(s)) > 300 for s in story):
                problems.append(f"{pw}: story 는 5줄·각 300자까지입니다")
            check_clean_bg(p.get("cleanBg"), pw, tid, problems, notes)
            check_audio(p.get("audio"), pw, problems, notes, required=True)
            check_audio(p.get("congratsAudio"), pw + " 축하 인사", problems, notes, required=True)
            check_timer(p, pw, problems)
            items = p.get("items") or []
            if not (1 <= len(items) <= 6):
                problems.append(f"{pw}: items 는 1~6개여야 합니다 ({len(items)})")
            keys = set()
            orders = {}
            has_drag = any(isinstance(it, dict) and it.get("dragTarget") for it in items)
            if has_drag and not p.get("cleanBg"):
                notes.append(f"{pw}: 드래그 소품이 있는데 cleanBg 가 없습니다 — 원래 자리를 보간으로 지운다")
            for ii, it in enumerate(items):
                iw = f"{pw} 소품{ii + 1}"
                key = str(it.get("key", ""))
                if not ID.match(key):
                    problems.append(f"{iw}: key 형식이 잘못되었습니다 ({key!r})")
                elif key in keys:
                    problems.append(f"{iw}: key 가 쪽 안에서 중복입니다 ({key})")
                keys.add(key)
                if not str(it.get("name", "")).strip():
                    problems.append(f"{iw}: name 이 없습니다")
                elif len(str(it["name"])) > 24:
                    problems.append(f"{iw}: name 이 24자를 넘습니다")
                for c in ("x", "y"):
                    v = it.get(c)
                    if not isinstance(v, (int, float)) or not (0 <= v <= 100):
                        problems.append(f"{iw}: {c} 는 0~100 이어야 합니다 ({v!r})")
                r = it.get("r")
                if not isinstance(r, (int, float)) or not (0.5 <= r <= 20):
                    problems.append(f"{iw}: r 은 0.5~20 이어야 합니다 ({r!r})")
                # 소품 대사·힌트는 빠지면 성향(mbti)/일반 모드에서 TTS(기계음)·무음으로 떨어지므로 필수(v2.0.19).
                check_audio(it.get("audio"), iw, problems, notes, required=True)
                check_audio(it.get("hintAudio"), iw + " 힌트", problems, notes, required=True)
                check_drag_target(it.get("dragTarget"), iw, problems)
                check_drag_image(it.get("dragImage"), iw, tid, problems, notes)
                if it.get("dragImage") and it.get("dragTarget") is None:
                    notes.append(f"{iw}: dragImage 는 있는데 dragTarget 이 없습니다 — 끌 곳이 없어 쓰이지 않는다")
                check_drag_order(it.get("dragOrder"), iw, problems)
                if it.get("dragOrder") is not None:
                    orders.setdefault(it.get("dragOrder"), []).append(key)
                    if it.get("dragTarget") is None:
                        notes.append(f"{iw}: dragOrder 는 있는데 dragTarget 이 없습니다 — 순서만 잠근다")
                total_items += 1
            for o, ks in sorted(orders.items(), key=lambda kv: (isinstance(kv[0], int), str(kv[0]))):
                if isinstance(o, int) and len(ks) > 1:
                    problems.append(f"{pw}: dragOrder {o} 가 둘 이상입니다 ({', '.join(ks)})")

        for img in covers:
            f = ROOT / img
            if not f.is_file():
                problems.append(f"{where}: 그림 파일이 없습니다 — {img}")
            elif f.stat().st_size == 0:
                problems.append(f"{where}: 그림 파일이 비어 있습니다 — {img}")

    print(f"테마 {len(themes)}편 · 소품 {total_items}개 · {path}")
    for n in notes:
        print("  참고:", n)
    if problems:
        print(f"\n고칠 곳 {len(problems)}개:")
        for p in problems:
            print("  -", p)
        return 1
    print("형식 이상 없음 ✓")
    return 0


if __name__ == "__main__":
    target = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "catalog.json"
    sys.exit(check(target))
