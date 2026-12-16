#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""제2쪽(p2.jpg) 그림에 맞춰 catalog.json 의 소품 핀 좌표와 78수 드래그 목표를 맞춘다.

좌표의 근거는 render_leesedol_p2.py 가 그린 자리(themes/leesedol_alphago/p2_layout.json)다.
그림을 다시 그리면 이 스크립트를 다시 돌린다.

    python3 apply_leesedol_pins.py          # catalog.json 갱신
    python3 apply_leesedol_pins.py --check  # 바뀔 값만 보여 주기
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
CATALOG = HERE / "catalog.json"
LAYOUT = HERE / "themes" / "leesedol_alphago" / "p2_layout.json"
TID = "leesedol_alphago"

# 소품마다 그림에서 차지하는 크기에 맞춘 반경(%)
RADIUS = {
    "match_clock": 10.0,
    "score_sheet": 12.0,
    "stone_bowl": 10.5,
    "white_78": 3.6,
}
DRAG_R = 5.0
DRAG_LABEL = "78수 자리에 착수하기"


def main():
    layout = json.loads(LAYOUT.read_text(encoding="utf-8"))
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    theme = next(t for t in data["themes"] if t.get("id") == TID)
    page = next(p for p in theme["pages"] if p["id"] == TID + "_p2")

    changes = []
    for item in page["items"]:
        key = item["key"]
        if key in layout["items"]:
            x, y = layout["items"][key]["pct"]
            r = RADIUS.get(key, item["r"])
            if (item["x"], item["y"], item["r"]) != (x, y, r):
                changes.append("%s: (%.1f, %.1f, r%.1f) ← (%.1f, %.1f, r%.1f)"
                               % (key, x, y, r, item["x"], item["y"], item["r"]))
                item["x"], item["y"], item["r"] = x, y, r
        if item.get("dragTarget"):
            tx, ty = layout["move78"]["pct"]
            dt = item["dragTarget"]
            if (dt["x"], dt["y"], dt["r"]) != (tx, ty, DRAG_R):
                changes.append("dragTarget: (%.1f, %.1f, r%.1f) ← (%.1f, %.1f, r%.1f)"
                               % (tx, ty, DRAG_R, dt["x"], dt["y"], dt["r"]))
                dt["x"], dt["y"], dt["r"] = tx, ty, DRAG_R

    page["image"] = layout["image"]
    page["aspect"] = layout["aspect"]

    for c in changes:
        print("  " + c)
    if not changes:
        print("바뀐 값 없음")
        return 0
    if "--check" in sys.argv:
        return 0
    data["updatedAt"] = "2026-12-16T10:40:00+09:00"
    CATALOG.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("catalog.json 저장")
    return 0


if __name__ == "__main__":
    sys.exit(main())
