#!/usr/bin/env python3
"""스토리 숨은그림 — 성우(mp3) 만들기.

catalog.json 의 각 테마·쪽에 대해
  themes/<id>/audio/<f|m>/p<쪽번호>.mp3      쪽 내레이션(story 문장 합본)
  themes/<id>/audio/<f|m>/p<쪽번호>_<key>.mp3  소품 발견 대사(line)
를 edge-tts 로 만든다. 이미 있는 파일은 건너뛴다(--force 로 다시 만든다).

사용:
  python3 make_audio.py                 # 전부
  python3 make_audio.py --theme alice   # 한 편만
  python3 make_audio.py --voice f       # 한 목소리만
  python3 make_audio.py --force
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


def jobs(catalog, theme_filter=None, voice_filter=None):
    """(voice, out_path, text) 목록."""
    out = []
    for theme in catalog["themes"]:
        tid = theme["id"]
        if theme_filter and tid != theme_filter:
            continue
        for pi, page in enumerate(theme["pages"], 1):
            story = " ".join(page.get("story") or []).strip()
            if story:
                for v in VOICES:
                    if voice_filter and v != voice_filter:
                        continue
                    p = os.path.join(ROOT, "themes", tid, "audio", v, "p%d.mp3" % pi)
                    out.append((v, p, story))
            congrats = (page.get("congrats") or "").strip()
            if congrats:
                for v in VOICES:
                    if voice_filter and v != voice_filter:
                        continue
                    p = os.path.join(ROOT, "themes", tid, "audio", v, "p%d_congrats.mp3" % pi)
                    out.append((v, p, congrats))
            for item in page.get("items") or []:
                line = (item.get("line") or "").strip()
                if not line:
                    continue
                for v in VOICES:
                    if voice_filter and v != voice_filter:
                        continue
                    p = os.path.join(
                        ROOT, "themes", tid, "audio", v, "p%d_%s.mp3" % (pi, item["key"])
                    )
                    out.append((v, p, line))
    return out


async def speak(voice, path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".part"
    c = edge_tts.Communicate(text, VOICES[voice][0], rate=VOICES[voice][1])
    await c.save(tmp)
    os.replace(tmp, path)


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme")
    ap.add_argument("--voice", choices=list(VOICES))
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--write-catalog", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="이번 실행에서 만들 최대 개수")
    args = ap.parse_args()

    catalog = load()
    todo = jobs(catalog, args.theme, args.voice)
    made = skipped = failed = 0
    for voice, path, text in todo:
        if os.path.isfile(path) and os.path.getsize(path) > 1000 and not args.force:
            skipped += 1
            continue
        if args.limit and made >= args.limit:
            print("LIMIT")
            break
        try:
            await speak(voice, path, text)
            made += 1
            print("ok", os.path.relpath(path, ROOT), os.path.getsize(path))
        except Exception as e:  # noqa: BLE001
            failed += 1
            print("FAIL", os.path.relpath(path, ROOT), repr(e), file=sys.stderr)
    print("made=%d skipped=%d failed=%d total=%d" % (made, skipped, failed, len(todo)))

    if args.write_catalog:
        write_catalog(catalog)


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def write_catalog(catalog):
    for theme in catalog["themes"]:
        tid = theme["id"]
        for pi, page in enumerate(theme["pages"], 1):
            story = " ".join(page.get("story") or []).strip()
            if story:
                page["audio"] = {
                    v: "themes/%s/audio/%s/p%d.mp3" % (tid, v, pi) for v in VOICES
                }
            congrats = (page.get("congrats") or "").strip()
            if congrats:
                page["congratsAudio"] = {
                    v: "themes/%s/audio/%s/p%d_congrats.mp3" % (tid, v, pi) for v in VOICES
                }
            for item in page.get("items") or []:
                if (item.get("line") or "").strip():
                    item["audio"] = {
                        v: "themes/%s/audio/%s/p%d_%s.mp3" % (tid, v, pi, item["key"])
                        for v in VOICES
                    }
    with open(CATALOG, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("catalog.json audio 필드 갱신")


if __name__ == "__main__":
    asyncio.run(main())
