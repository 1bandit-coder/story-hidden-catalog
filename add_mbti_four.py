#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《그림으로 보는 나의 MBTI 테스트》(mbti_four) — 미리보기(preview) 책으로 카탈로그에 추가.

    python3 add_mbti_four.py

· mode: "mbti" · 쪽마다 pick(하나만 고르기) · 소품마다 trait(E/I·S/N·T/F·J/P)
· preview: true — 아직 공개하지 않고 ‘스찾 관리자’(관리자 모드)에서만 책장에 꽂힌다.
· 그림: tools/mbti_art/*.jpg(앱 빌드 폴더) → themes/mbti_four/ 로 복사.
"""
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SRC = pathlib.Path("/workspace/work/StoryHiddenObject_v114/tools/mbti_art")
TID = "mbti_four"


def item(key, name, icon, trait, x, y, r, hint, line):
    return {"key": key, "name": name, "icon": icon, "trait": trait,
            "x": x, "y": y, "r": r, "hint": hint, "line": line}


def page(n, title, story, congrats, items):
    return {
        "id": "%s_p%d" % (TID, n),
        "title": title,
        "image": "themes/%s/p%d.jpg" % (TID, n),
        "aspect": [1280, 853],
        "hero": {"name": "탐정", "cx": 50, "cy": 14},
        "story": story,
        "congrats": congrats,
        "items": items,
        "mode": "mbti",
        "pick": True,
    }


theme = {
    "id": TID,
    "title": "그림으로 보는 나의 MBTI 테스트",
    "subtitle": "🧠 그림 심리 · 장면 4개 · MBTI 16유형",
    "accent": "#6a4a9c",
    "shelf": "🧠 MBTI 테스트",
    "category": "🧠 MBTI 테스트",
    "mode": "mbti",
    "preview": True,
    "coverFocus": [50, 45],
    "cover": "themes/%s/cover.jpg" % TID,
    "intro": [
        "네 장면의 그림 속을 천천히 걸어 보세요.",
        "장면마다 ‘가장 먼저 눈이 가는 물건’ 하나를 고르면, 그 선택이 네 글자로 모여요.",
        "네 번의 선택이 끝나면 나의 MBTI 16유형 카드가 완성돼요.",
    ],
    "ending": "네 장면의 선택으로 나의 유형 카드를 완성했어요. 친구와 바꿔 보면 더 재미있어요!",
    "pages": [
        page(
            1, "주말 오후의 광장",
            [
                "햇살이 좋은 주말 오후, 광장에는 사람들의 웃음소리와 음악이 가득해요.",
                "그리고 그 옆, 유리창 안쪽에는 조용히 책을 읽는 창가 자리가 있어요.",
                "이 장면에서 가장 먼저 눈이 가는 물건 하나를 골라 주세요.",
            ],
            "좋아요. 다음 장면으로 넘어가 볼까요?",
            [
                item("guitar", "거리 악사의 기타", "🎸", "E", 7.6, 80.5, 6.5,
                     "광장 왼쪽 분수대에 기대어 세워 둔 나무 기타를 찾아보세요.",
                     "광장의 기타 소리에 먼저 마음이 갔네요. 사람과 소리 속에서 기운을 얻는 E, 외향 쪽이에요."),
                item("balloons", "풍선 다발", "🎈", "E", 91.4, 35.8, 7.5,
                     "오른쪽 가로등에 묶인 알록달록한 풍선을 찾아보세요.",
                     "사람들을 부르는 풍선이 먼저 눈에 들어왔네요. 왁자한 자리가 즐거운 E, 외향 쪽이에요."),
                item("book", "펼쳐 둔 이야기책", "📖", "I", 65.6, 66.2, 6.5,
                     "유리창 안쪽 창가 자리에 놓인 두꺼운 책을 찾아보세요.",
                     "창가에 펼쳐 둔 책이 먼저 손에 잡혔네요. 혼자만의 고요가 편한 I, 내향 쪽이에요."),
                item("headphones", "헤드폰", "🎧", "I", 82.2, 71.7, 5.5,
                     "창가 자리 팔걸이에 걸쳐진 헤드폰을 찾아보세요.",
                     "헤드폰이 먼저 눈에 들어왔네요. 바깥 소리를 잠시 접어 두는 I, 내향 쪽이에요."),
            ],
        ),
        page(
            2, "밤의 다락방",
            [
                "밤이 깊은 다락방 창문으로 별이 쏟아져 들어와요.",
                "책상 위에는 낮에 만지던 도구들이, 벽에는 커다란 별자리 그림이 걸려 있어요.",
                "이 장면에서 가장 먼저 눈이 가는 물건 하나를 골라 주세요.",
            ],
            "좋아요. 다음 장면으로 넘어가 볼까요?",
            [
                item("toolbox", "공구 상자", "🧰", "S", 9.9, 84.5, 7.0,
                     "바닥 왼쪽, 뚜껑이 열린 빨간 공구 상자를 찾아보세요.",
                     "공구 상자에 먼저 손이 갔네요. 지금 손에 잡히는 것부터 보는 S, 감각 쪽이에요."),
                item("globe", "지구의", "🌍", "S", 27.3, 55.1, 6.5,
                     "책상 옆에 놓인 커다란 지구의를 찾아보세요.",
                     "지구의가 먼저 눈에 들어왔네요. 실제로 있는 것을 확인하는 S, 감각 쪽이에요."),
                item("telescope", "망원경", "🔭", "N", 80.5, 46.9, 8.0,
                     "둥근 창가에 세워 둔 놋쇠 망원경을 찾아보세요.",
                     "망원경에 먼저 눈이 갔네요. 저 너머를 상상하는 N, 직관 쪽이에요."),
                item("starchart", "별자리 지도", "✨", "N", 57.4, 17.6, 9.0,
                     "책상 위쪽 벽에 걸린 커다란 별자리 그림을 찾아보세요.",
                     "별자리 지도가 먼저 보였네요. 이야기와 의미를 먼저 보는 N, 직관 쪽이에요."),
            ],
        ),
        page(
            3, "비 오는 저녁의 사무소",
            [
                "빗소리가 창을 두드리는 저녁, 작은 탐정 사무소의 등이 켜졌어요.",
                "책상 위에는 체스판과 저울이, 소파 위에는 잠든 고양이와 김이 오르는 차가 있어요.",
                "이 장면에서 가장 먼저 눈이 가는 물건 하나를 골라 주세요.",
            ],
            "좋아요. 마지막 장면으로 넘어가 볼까요?",
            [
                item("chess", "체스판", "♟️", "T", 22.7, 51.5, 8.0,
                     "책상 왼쪽에 놓인 체스판을 찾아보세요.",
                     "체스판이 먼저 눈에 들어왔네요. 수를 따져 보는 T, 사고 쪽이에요."),
                item("scale", "놋쇠 저울", "⚖️", "T", 40.8, 48.3, 6.0,
                     "체스판 옆, 두 접시가 달린 놋쇠 저울을 찾아보세요.",
                     "저울이 먼저 보였네요. 저울질해 판단하는 T, 사고 쪽이에요."),
                item("cat", "잠든 고양이", "🐈", "F", 74.6, 55.1, 7.5,
                     "오른쪽 가죽 소파 위, 웅크리고 잠든 고양이를 찾아보세요.",
                     "잠든 고양이가 먼저 눈에 밟혔네요. 마음이 먼저 가는 F, 감정 쪽이에요."),
                item("tea", "따뜻한 차", "🍵", "F", 81.5, 76.8, 6.0,
                     "오른쪽 작은 탁자 위, 김이 오르는 찻잔을 찾아보세요.",
                     "따뜻한 찻잔이 먼저 손에 닿네요. 누군가를 챙기는 마음의 F, 감정 쪽이에요."),
            ],
        ),
        page(
            4, "여행 떠나는 아침",
            [
                "햇살이 좋은 아침, 현관에는 여행 준비가 한창이에요.",
                "한쪽에는 반듯하게 싼 여행 가방과 체크리스트가, 다른 쪽에는 활짝 열린 배낭과 지도가 있어요.",
                "마지막 장면이에요. 가장 먼저 눈이 가는 물건 하나를 골라 주세요.",
            ],
            "네 번의 선택이 끝났어요!",
            [
                item("suitcase", "여행 가방", "🧳", "J", 8.6, 76.5, 8.0,
                     "현관 왼쪽, 반듯하게 세워 둔 여행 가방을 찾아보세요.",
                     "반듯하게 싼 여행 가방이 먼저 보였네요. 미리 준비하는 J, 판단 쪽이에요."),
                item("checklist", "체크리스트 수첩", "📝", "J", 29.7, 41.0, 7.0,
                     "가방 옆 장 위에 펼쳐 둔 수첩과 연필을 찾아보세요.",
                     "체크 표시가 가득한 수첩이 먼저 눈에 들어왔네요. 하나씩 확인하는 J, 판단 쪽이에요."),
                item("map", "펼친 지도", "🗺️", "P", 60.5, 51.0, 8.0,
                     "가운데 신발 벤치 위, 크게 펼친 종이 지도를 찾아보세요.",
                     "펼친 지도가 먼저 눈에 들어왔네요. 가는 대로 길을 찾는 P, 인식 쪽이에요."),
                item("backpack", "열린 배낭", "🎒", "P", 86.0, 82.0, 8.5,
                     "오른쪽 바닥에 옆으로 넘어진 배낭을 찾아보세요.",
                     "활짝 열린 배낭이 먼저 보였네요. 일단 떠나고 보는 P, 인식 쪽이에요."),
            ],
        ),
    ],
    "status": "active",
}


def main() -> int:
    dst = ROOT / "themes" / TID
    dst.mkdir(parents=True, exist_ok=True)
    for name in ("cover", "p1", "p2", "p3", "p4"):
        src = SRC / (name + ".jpg")
        if not src.is_file():
            print("그림이 없습니다:", src)
            return 1
        shutil.copyfile(src, dst / (name + ".jpg"))
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    data["themes"] = [t for t in data["themes"] if t.get("id") != TID] + [theme]
    data["updatedAt"] = "2026-12-15T11:40:00+09:00"
    CATALOG.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("added", TID, "· themes:", len(data["themes"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
