#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""책장 이름 앞에 이모지 1개를 붙여 통일한다 (catalog.json).

    python3 unify_shelf_emoji.py            # 실제 반영
    python3 unify_shelf_emoji.py --dry-run  # 무엇이 바뀔지만 본다
"""
import json
import pathlib
import sys
from datetime import datetime, timedelta, timezone

ROOT = pathlib.Path(__file__).resolve().parent
PATH = ROOT / "catalog.json"

MAP = {
    "고전 동화": "📖 고전 동화",
    "마음 동화": "🌿 마음 동화",
    "추리·미스터리": "🕵️ 추리·미스터리",
    "환상 모험": "✨ 환상 모험",
    "케이팝 스토리": "🎤 케이팝 스토리",
    "K-드라마": "💌 K-드라마",
    "트렌드·일상": "☕ 트렌드·일상",
    "케데헌": "⚔️ 케데헌",
    "요리": "🍳 요리",
    "뮤지컬": "🎭 뮤지컬",
    "바둑": "⚫ 바둑",
    "역사": "🏯 역사",
    # 계획서에 없던 미등록 책장
    "꿈과 도전": "🌟 꿈과 도전",
    "연애": "💕 연애",
    "뮤직비디오": "🎬 뮤직비디오",  # 이미 있는 🎬 뮤직비디오 로 합친다
}
KEEP = ("🔍 CSI 추리", "🧠 MBTI 테스트", "🎬 뮤직비디오", "🚀 인류의 도전")


def main() -> int:
    dry = "--dry-run" in sys.argv
    data = json.loads(PATH.read_text(encoding="utf-8"))
    changed_themes = []

    for t in data.get("themes", []):
        old = t.get("shelf")
        new = MAP.get(old, old)
        if new != old:
            t["shelf"] = new
            changed_themes.append((t.get("id"), old, new))
        # category 가 책장 이름과 같던 경우에만 함께 바꾼다.
        if t.get("category") is not None and MAP.get(t["category"], t["category"]) != t["category"]:
            t["category"] = MAP[t["category"]]

    shelves = data.get("shelves") or []
    new_shelves, seen = [], set()
    changed_shelves = []
    for s in shelves:
        n = MAP.get(s, s)
        if n != s:
            changed_shelves.append((s, n))
        if n in seen:
            continue  # 통일 뒤 같은 이름이 둘이면 하나만 남긴다
        seen.add(n)
        new_shelves.append(n)
    data["shelves"] = new_shelves

    kst = timezone(timedelta(hours=9))
    data["updatedAt"] = datetime.now(kst).replace(microsecond=0).isoformat()

    print("바뀐 테마 %d편" % len(changed_themes))
    for tid, old, new in changed_themes:
        print("  -", tid, ":", old, "→", new)
    print("바뀐 shelves 항목 %d개 · 정리 후 책장 %d개" % (len(changed_shelves), len(new_shelves)))
    for old, new in changed_shelves:
        print("  *", old, "→", new)
    print("updatedAt =", data["updatedAt"])
    missing = [s for s in new_shelves if s not in KEEP and s != MAP.get(s, s)]
    if missing:
        print("이모지 없는 책장:", missing)
    leftover = [s for s in new_shelves if not any(ord(c) > 0x2000 for c in s)]
    print("이모지 없는 책장(최종):", leftover or "없음")

    if not dry:
        PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("저장했습니다:", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
