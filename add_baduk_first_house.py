#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《흑돌이와 백돌이의 첫 집》 v1.0 (미공개 preview:true) ⚫ 바둑 1호 테마를 catalog.json 에 넣는다.

  python3 add_baduk_first_house.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_baduk_first_house.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· 4쪽 · 소품 20개 (쪽마다 쉬움 2 + 빼꼼 숨김 2 + 고난도 1)
· "preview": true (스찾 관리자 검수 전까지 비공개)
· shelf: "⚫ 바둑" (기존 빈 책장 · shelves 에 이미 있음 · 없으면 추가)
· 그림 : themes/baduk_first_house/cover.jpg · p1~p4.jpg (1280×720)
· BGM  : bgm/bgm_baduk_first_house.mp3 (music CLI AI 연주곡 — 어쿠스틱 피아노·마림바·하프·가벼운 스트링,
         보컬 없음, 60.000초 · 모노 44.1kHz 96kbps · -19.5 LUFS · LRA 5.6 LU · TP -2.1 dBFS ·
         도입 무음 0 · 2초 페이드 인/아웃)
· 성우 : make_audio.py --theme baduk_first_house (f SunHiNeural / m InJoonNeural, rate -4%)
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SHELF = "⚫ 바둑"
TID = "baduk_first_house"

THEME = json.loads(r"""
{
 "id": "baduk_first_house",
 "title": "흑돌이와 백돌이의 첫 집",
 "subtitle": "번갈아 놓이며 이어지는 길",
 "shelf": "⚫ 바둑",
 "preview": true,
 "accent": "#3a3a3a",
 "cover": "themes/baduk_first_house/cover.jpg",
 "coverFocus": [
  50,
  45
 ],
 "bgm": "bgm/bgm_baduk_first_house.mp3",
 "intro": [
  "바둑판 언덕에 아침이 왔어요. 검은 돌 하나가 먼저 자리를 잡았지요.",
  "혼자서는 작은 점이었어요. 그런데 점은, 이어질 준비를 하고 있었어요."
 ],
 "ending": "혼자서는 점, 번갈아 놓이면 길이 되고, 둘러싼 빈자리는 집이 돼요. 오늘도 흑돌이와 백돌이는 번갈아 놓이며, 함께 이어지는 중이에요.",
 "game": {
  "name": "문장 조각 모으기",
  "stamps": 4,
  "rule": "쪽마다 흑돌이와 백돌이를 번갈아 한 번 터치하면 문장 조각을 모은다. 누르지 않고 넘겨도 이야기는 그대로이며, 조작한 독자만 주인공이 된다.",
  "reward": "혼자서는 점, 번갈아 놓이면 길이 되고, 둘러싼 빈자리는 집이 돼요.",
  "fragments": [
   "혼자서는 점,",
   "번갈아 놓이면",
   "길이 되고,",
   "둘러싼 빈자리는 집이 돼요."
  ]
 },
 "pages": [
  {
   "id": "baduk_first_house_p1",
   "title": "첫 돌의 아침",
   "image": "themes/baduk_first_house/p1.jpg",
   "story": [
    "흑돌이는 언덕 한가운데에 앉아 멀리 보았어요. 사방이 조용했지요.",
    "“혼자서는 점이구나.” 흑돌이는 그래도 웃었어요. 첫 점이 있어야 다음 이야기가 시작되니까요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 첫 점을 보았네요.",
   "items": [
    {
     "key": "red_fan",
     "name": "빨간 부채",
     "x": 18.5,
     "y": 74,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 앞쪽, 활짝 펼쳐진 빨간 반달을 찾아보세요.",
     "line": "빨간 부채예요. 아침 바람을 살랑 일으켜요."
    },
    {
     "key": "persimmon",
     "name": "주황 감",
     "x": 86.8,
     "y": 20.7,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "오른쪽 위 가지에 매달린 동그란 주황빛을 찾아보세요.",
     "line": "주황 감이에요. 가지 끝에 달처럼 매달려 있어요."
    },
    {
     "key": "morning_glory",
     "name": "보라 나팔꽃",
     "x": 6.1,
     "y": 43.6,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "왼쪽 풀숲 가장자리, 나팔처럼 벌어진 보랏빛을 찾아보세요.",
     "line": "보라 나팔꽃이에요. 풀숲에서 아침을 불러요."
    },
    {
     "key": "blue_bird",
     "name": "파랑새",
     "x": 62.8,
     "y": 45.9,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "흑돌이 오른쪽 덤불 뒤에서 얼굴을 내민 파란 친구를 찾아보세요.",
     "line": "파랑새예요. 덤불 뒤에서 빼꼼 보고 있어요."
    },
    {
     "key": "turquoise_bead",
     "name": "작은 청록 구슬",
     "x": 44.7,
     "y": 92.9,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "아래쪽 풀밭, 반짝이는 작은 청록 점을 찾아보세요. 하나뿐이에요.",
     "line": "작은 청록 구슬이에요. 풀 사이에서 빛나요."
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "⚫",
    "x": 50.8,
    "y": 47.8,
    "r": 11.0,
    "prompt": "흑돌이를 살짝 눌러 보세요. 문장 조각이 열려요.",
    "success": "문장 조각을 모았어요 — ‘혼자서는 점,’",
    "fragment": "혼자서는 점,"
   },
   "animation": {
    "ambient": "햇살과 잎 그림자가 아주 느리게 흔들린다",
    "touch": "주인공 돌 둘레에 옅은 빛 고리가 한 번 번진다"
   },
   "aspect": [
    1280,
    720
   ],
   "hero": {
    "name": "흑돌이",
    "cx": 50.8,
    "cy": 47.8
   }
  },
  {
   "id": "baduk_first_house_p2",
   "title": "번갈아 놓이는 마음",
   "image": "themes/baduk_first_house/p2.jpg",
   "story": [
    "그때 백돌이가 옆자리에 톡, 앉았어요. 색은 달랐지만 웃는 얼굴은 닮아 있었지요.",
    "검은 돌 다음에는 하얀 돌. 번갈아 놓이면, 서로의 자리가 더 또렷해졌어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 번갈아 놓이는 마음을 보았네요.",
   "items": [
    {
     "key": "blue_umbrella",
     "name": "파란 우산",
     "x": 15,
     "y": 21.7,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 위, 활짝 펴진 파란 지붕을 찾아보세요.",
     "line": "파란 우산이에요. 햇살 아래 그늘을 만들어요."
    },
    {
     "key": "sunflower",
     "name": "노란 해바라기",
     "x": 86.5,
     "y": 18,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "오른쪽 위, 노란 꽃잎이 둥글게 핀 큰 얼굴을 찾아보세요.",
     "line": "노란 해바라기예요. 해를 닮아 환해요."
    },
    {
     "key": "white_rabbit",
     "name": "하얀 토끼",
     "x": 91.5,
     "y": 73.7,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 아래 그릇 뒤에서 귀를 세운 하얀 친구를 찾아보세요.",
     "line": "하얀 토끼예요. 그릇 뒤에서 귀를 쫑긋 세웠어요."
    },
    {
     "key": "yellow_chick",
     "name": "노란 병아리",
     "x": 12.4,
     "y": 82.2,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "왼쪽 아래 풀숲에 반쯤 숨은 노란 친구를 찾아보세요.",
     "line": "노란 병아리예요. 풀숲에서 빼꼼 나와요."
    },
    {
     "key": "red_button",
     "name": "작은 빨간 단추",
     "x": 50.3,
     "y": 83.8,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "아래쪽 나무판 위, 구멍이 뚫린 작은 빨간 동그라미를 찾아보세요. 하나뿐이에요.",
     "line": "작은 빨간 단추예요. 판 위에 콕 놓여 있어요."
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "⚪",
    "x": 61.3,
    "y": 54.6,
    "r": 11.0,
    "prompt": "백돌이를 살짝 눌러 보세요. 문장 조각이 열려요.",
    "success": "문장 조각을 모았어요 — ‘번갈아 놓이면’",
    "fragment": "번갈아 놓이면"
   },
   "animation": {
    "ambient": "햇살과 잎 그림자가 아주 느리게 흔들린다",
    "touch": "주인공 돌 둘레에 옅은 빛 고리가 한 번 번진다"
   },
   "aspect": [
    1280,
    720
   ],
   "hero": {
    "name": "백돌이",
    "cx": 61.3,
    "cy": 54.6
   }
  },
  {
   "id": "baduk_first_house_p3",
   "title": "이어지는 길",
   "image": "themes/baduk_first_house/p3.jpg",
   "story": [
    "돌들이 하나씩 이어지자 개울을 건너는 길이 생겼어요. 흑돌이와 백돌이가 앞장섰지요.",
    "한 걸음씩 번갈아 디디니, 혼자서는 못 건널 물도 건널 수 있었어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 이어지는 길을 건넜네요.",
   "items": [
    {
     "key": "pink_ribbon",
     "name": "분홍 리본",
     "x": 6,
     "y": 41.4,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 나무줄기에 크게 묶인 분홍 매듭을 찾아보세요.",
     "line": "분홍 리본이에요. 나무가 선물처럼 묶여 있어요."
    },
    {
     "key": "blue_boat",
     "name": "파란 배",
     "x": 80,
     "y": 81.1,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "오른쪽 아래 물 위에 떠 있는 파란 탈것을 찾아보세요.",
     "line": "파란 배예요. 물 위에서 둥둥 떠 있어요."
    },
    {
     "key": "green_turtle",
     "name": "초록 거북",
     "x": 23.8,
     "y": 69.8,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "왼쪽 물가 풀숲에서 얼굴을 내민 초록 친구를 찾아보세요.",
     "line": "초록 거북이에요. 물가에서 천천히 나와요."
    },
    {
     "key": "orange_butterfly",
     "name": "주황 나비",
     "x": 74.3,
     "y": 11.1,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 위 잎사귀 사이, 날개를 편 주황 친구를 찾아보세요.",
     "line": "주황 나비예요. 잎 사이를 살랑 날아요."
    },
    {
     "key": "silver_bell",
     "name": "작은 은색 종",
     "x": 68.7,
     "y": 47,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "다리 아래 매달린 반짝이는 작은 종 모양을 찾아보세요. 하나뿐이에요.",
     "line": "작은 은색 종이에요. 다리 아래에서 딸랑일 것 같아요."
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "⚫",
    "x": 31.9,
    "y": 48.9,
    "r": 11.0,
    "prompt": "흑돌이를 살짝 눌러 보세요. 문장 조각이 열려요.",
    "success": "문장 조각을 모았어요 — ‘길이 되고,’",
    "fragment": "길이 되고,"
   },
   "animation": {
    "ambient": "햇살과 잎 그림자가 아주 느리게 흔들린다",
    "touch": "주인공 돌 둘레에 옅은 빛 고리가 한 번 번진다"
   },
   "aspect": [
    1280,
    720
   ],
   "hero": {
    "name": "흑돌이",
    "cx": 31.9,
    "cy": 48.9
   }
  },
  {
   "id": "baduk_first_house_p4",
   "title": "둘러싼 빈자리",
   "image": "themes/baduk_first_house/p4.jpg",
   "story": [
    "노을이 질 무렵, 돌들은 둥글게 모여 가운데 빈자리를 둘렀어요. 그 안에 작은 새싹이 돋아 있었지요.",
    "흑돌이와 백돌이는 나란히 앉았어요. 둘러싼 빈자리는, 모두가 쉬어 가는 집이 되었어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 빈자리의 집에 닿았네요.",
   "items": [
    {
     "key": "red_lantern",
     "name": "빨간 등불",
     "x": 8.4,
     "y": 22,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 위 가지에 매달린 둥글고 빨간 빛을 찾아보세요.",
     "line": "빨간 등불이에요. 노을보다 먼저 환해요."
    },
    {
     "key": "teal_bicycle",
     "name": "청록 자전거",
     "x": 89.8,
     "y": 31.4,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "오른쪽 울타리 옆, 바퀴가 둘 달린 청록 탈것을 찾아보세요.",
     "line": "청록 자전거예요. 울타리 옆에서 쉬고 있어요."
    },
    {
     "key": "white_cat",
     "name": "하얀 고양이",
     "x": 7.6,
     "y": 74,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "왼쪽 아래 울타리 뒤에서 얼굴을 내민 하얀 친구를 찾아보세요.",
     "line": "하얀 고양이예요. 울타리 뒤에서 웃고 있어요."
    },
    {
     "key": "purple_iris",
     "name": "보라 붓꽃",
     "x": 93.7,
     "y": 62.5,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 덤불 속, 노란 줄무늬를 가진 보랏빛 꽃을 찾아보세요.",
     "line": "보라 붓꽃이에요. 덤불 속에서 노을을 봐요."
    },
    {
     "key": "pink_shell",
     "name": "작은 분홍 조개",
     "x": 42.2,
     "y": 94.1,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "아래쪽 길 위, 부채처럼 펼쳐진 작은 분홍빛을 찾아보세요. 하나뿐이에요.",
     "line": "작은 분홍 조개예요. 길 위에 콕 놓여 있어요."
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "⚪",
    "x": 55,
    "y": 48,
    "r": 11.0,
    "prompt": "백돌이를 살짝 눌러 보세요. 문장 조각이 열려요.",
    "success": "문장 조각을 모았어요 — ‘둘러싼 빈자리는 집이 돼요.’",
    "fragment": "둘러싼 빈자리는 집이 돼요."
   },
   "animation": {
    "ambient": "햇살과 잎 그림자가 아주 느리게 흔들린다",
    "touch": "주인공 돌 둘레에 옅은 빛 고리가 한 번 번진다"
   },
   "aspect": [
    1280,
    720
   ],
   "hero": {
    "name": "백돌이",
    "cx": 55,
    "cy": 48
   }
  }
 ],
 "version": "1.0",
 "soul": {
  "theme": "혼자서는 점이지만 번갈아 이어지면 길이 되고, 둘러싼 빈자리는 집이 된다. 승패 강의가 아니라 함께 이어지는 상상 여행이다.",
  "reading": {
   "child": "색이 다른 친구와 번갈아 손잡으면 길이 생긴다는 이야기",
   "adult": "혼자 점이던 자리가 관계로 이어져 집이 되는 과정"
  },
  "fragments": [
   {
    "page": 1,
    "fragment": "혼자서는 점,"
   },
   {
    "page": 2,
    "fragment": "번갈아 놓이면"
   },
   {
    "page": 3,
    "fragment": "길이 되고,"
   },
   {
    "page": 4,
    "fragment": "둘러싼 빈자리는 집이 돼요."
   }
  ],
  "fullSentence": "혼자서는 점, 번갈아 놓이면 길이 되고, 둘러싼 빈자리는 집이 돼요."
 },
 "audioNote": "BGM: AI 음악도구(music CLI)로 새로 생성한 연주곡(보컬 없음, 60.000초, 모노 44.1kHz 96kbps, -19.5 LUFS, LRA 5.6 LU, TP -2.1 dBFS, 도입 무음 0, 2초 페이드 인/아웃). 성우: f SunHiNeural · m InJoonNeural(-4%)."
}
""")


def main():
    entry = json.loads(json.dumps(THEME))
    with open(CATALOG, encoding="utf-8") as f:
        catalog = json.load(f)
    themes = catalog["themes"]
    exists = any(t.get("id") == TID for t in themes)
    if exists and "--force" not in sys.argv:
        print("이미 있음:", TID, "(덮으려면 --force)")
        return
    themes[:] = [t for t in themes if t.get("id") != TID] + [entry]
    shelves = catalog.setdefault("shelves", [])
    for i, s in enumerate(shelves):
        if isinstance(s, dict) and s.get("name"):
            shelves[i] = s["name"]
    if SHELF not in shelves:
        shelves.append(SHELF)
        print("shelves 에 %r 추가 (위치 %d)" % (SHELF, shelves.index(SHELF)))
    catalog["updatedAt"] = datetime.datetime.now(
        datetime.timezone(datetime.timedelta(hours=9))).replace(microsecond=0).isoformat()
    with open(CATALOG, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("테마 %d편 저장 · %s · preview=%s · shelf=%r · 소품 %d개" % (
        len(themes), TID, entry.get("preview"), entry.get("shelf"),
        sum(len(p["items"]) for p in entry["pages"])))


if __name__ == "__main__":
    main()
