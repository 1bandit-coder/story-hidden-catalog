#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""catalog.json 에 《한산도 대첩: 학익진의 결전》 (hansando_battle) 가편을 넣는다.

    python3 add_hansando_battle.py            # catalog.json 갱신
    python3 add_hansando_battle.py --dry-run  # 무엇이 바뀔지만 출력

- 이미 같은 id 가 있으면 아무것도 하지 않는다(여러 번 돌려도 안전).
- 테마는 themes 배열 **끝에** 붙이고, bookshelf 목록(shelves)에 `역사` 가 없으면 더한다.
- 다른 테마·순서는 건드리지 않는다.
"""
import argparse
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
THEME = ROOT / "themes" / "hansando_battle" / "theme.json"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    theme = json.loads(THEME.read_text(encoding="utf-8"))
    tid = theme["id"]

    themes = catalog.setdefault("themes", [])
    if any(t.get("id") == tid for t in themes):
        print(f"{tid}: 이미 catalog.json 에 있습니다 — 그대로 둡니다")
        return 0

    themes.append(theme)

    shelf = theme.get("shelf")
    shelves = catalog.setdefault("shelves", [])
    if shelf and shelf not in shelves:
        shelves.append(shelf)
        print(f"shelves 에 '{shelf}' 추가")

    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    catalog["updatedAt"] = now.replace(microsecond=0).isoformat()

    print(f"{tid}: 테마 {len(theme['pages'])}쪽 · 소품 "
          f"{sum(len(p['items']) for p in theme['pages'])}개 추가")
    print(f"updatedAt → {catalog['updatedAt']}")

    if not args.dry_run:
        CATALOG.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("catalog.json 저장 완료")
    return 0


if __name__ == "__main__":
    sys.exit(main())
