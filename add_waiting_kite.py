#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《바람을 기다리는 연》 v1.0 (미공개 preview:true · 뮤즈) 내면동화 테마를 catalog.json 에 넣는다.

  python3 add_waiting_kite.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_waiting_kite.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· 4쪽 · 소품 19개 (1쪽 4개 — 노란 줄자 제거 / 2~4쪽 각 5개)
· "preview": true (스찾 관리자 검수 전까지 비공개) · creator: 뮤즈
· shelf: "🌟 꿈과 도전"
· 그림 : themes/waiting_kite/cover.jpg · p1~p4.jpg · ending.jpg (1008×760 수채화 동화)
         p1 은 노란 줄자를 지운 downloads/바람을기다리는연-p1-줄자제거.jpg 로 교체(남은 소품 4개 좌표 육안 재확인)
· 게임 : 쪽마다 연꼬리 리본 터치 → 네 가지 색 리본 수집(빨강→파랑→초록→보라)
· BGM  : bgm/bgm_waiting_kite.mp3 (music CLI AI 연주곡 — 펠트 피아노·어쿠스틱 기타·스트링·글로켄슈필,
         60.000초 · 모노 44.1kHz 96kbps · 도입 무음 0 · 2초 페이드 인/아웃 · -19.5 LUFS)
· 성우 : make_audio.py --theme waiting_kite --write-catalog (f SunHiNeural / m InJoonNeural, rate -4%)
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SHELF = "🌟 꿈과 도전"
TID = "waiting_kite"

THEME = json.loads(r"""
{
 "id": "waiting_kite",
 "creator": "뮤즈",
 "title": "바람을 기다리는 연",
 "subtitle": "기다림이 날개가 되는 날",
 "shelf": "🌟 꿈과 도전",
 "preview": true,
 "accent": "#e07b2a",
 "cover": "themes/waiting_kite/cover.jpg",
 "coverFocus": [
  50,
  45
 ],
 "endingImage": "themes/waiting_kite/ending.jpg",
 "bgm": "bgm/bgm_waiting_kite.mp3",
 "intro": [
  "지호에게는 꿈이 하나 있었어요. 자기가 만든 연을 하늘 높이 날리는 것이었지요.",
  "그런데 바람은, 기다린다고 바로 와 주지 않았어요."
 ],
 "ending": "해가 기울 무렵에도 연은 하늘에 떠 있었어요. 지호는 알았어요. 꿈은 서두른다고 날지 않고, 기다리고 준비한 사람에게 바람이 온다는 것을요. 네 가지 색 리본이 저녁 하늘에서 살랑거렸어요.",
 "game": {
  "name": "바람 리본 모으기",
  "stamps": 4,
  "rule": "쪽마다 연꼬리 리본을 터치하면 리본 한 가지 색을 모은다. 누르지 않고 넘겨도 이야기는 그대로이며, 조작한 독자만 주인공이 된다.",
  "reward": "빨강, 파랑, 초록, 보라 — 네 가지 색 리본을 다 모았어요!",
  "fragments": [
   "빨강 리본",
   "파랑 리본",
   "초록 리본",
   "보라 리본"
  ]
 },
 "pages": [
  {
   "id": "waiting_kite_p1",
   "title": "네 가지 색을 달고",
   "image": "themes/waiting_kite/p1.jpg",
   "story": [
    "지호는 아침부터 연을 만들었어요. 꼬리에는 빨강, 파랑, 초록, 보라, 네 가지 색 리본을 달았지요.",
    "“오늘은 꼭 하늘 높이 날 거야.” 지호는 연을 안고 언덕으로 달려갔어요."
   ],
   "congrats": "네 가지를 다 찾았어요! 연이 완성됐네요.",
   "items": [
    {
     "key": "scissors",
     "name": "초록 가위",
     "x": 15,
     "y": 68,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 탁자 위, 동그란 손잡이 두 개를 찾아보세요.",
     "line": "초록 가위예요. 종이를 싹둑 잘랐어요."
    },
    {
     "key": "spool",
     "name": "파란 실타래",
     "x": 86,
     "y": 64,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "오른쪽 탁자 위, 하얀 실이 감긴 파란 기둥을 찾아보세요.",
     "line": "파란 실타래예요. 연줄이 감겨 있어요."
    },
    {
     "key": "button",
     "name": "보라 단추",
     "x": 31,
     "y": 87,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "아래쪽 종이 옆, 구멍 네 개가 뚫린 보랏빛 동그라미를 찾아보세요.",
     "line": "보라 단추예요. 종이 옆에 숨어 있었어요."
    },
    {
     "key": "paperclip",
     "name": "작은 은색 클립",
     "x": 47,
     "y": 95,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "아래쪽 탁자 가장자리, 반짝이는 작은 고리를 찾아보세요. 하나뿐이에요.",
     "line": "작은 은색 클립이에요. 종이를 콕 집어 줘요."
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "🪁",
    "x": 80,
    "y": 84,
    "r": 11.0,
    "prompt": "연꼬리 리본을 살짝 눌러 보세요. 색 하나를 모아요.",
    "success": "리본을 모았어요 — 빨강 리본",
    "fragment": "빨강 리본"
   },
   "aspect": [
    1008,
    760
   ],
   "hero": {
    "name": "지호와 연",
    "cx": 80,
    "cy": 84
   }
  },
  {
   "id": "waiting_kite_p2",
   "title": "바람이 없는 언덕",
   "image": "themes/waiting_kite/p2.jpg",
   "story": [
    "언덕에 도착했지만 바람은 한 점도 없었어요. 연은 풀밭에 가만히 누워만 있었지요.",
    "지호는 연 옆에 앉아 하늘을 올려다보았어요. “바람아, 언제 올 거야?”"
   ],
   "congrats": "다섯 가지를 다 찾았어요! 기다림도 놀이가 됐네요.",
   "items": [
    {
     "key": "basket",
     "name": "빨간 바구니",
     "x": 8,
     "y": 76,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 아래, 손잡이가 달린 빨간 그릇을 찾아보세요.",
     "line": "빨간 바구니예요. 간식이 들어 있을까요?"
    },
    {
     "key": "bottle",
     "name": "파란 물병",
     "x": 92,
     "y": 82,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "오른쪽 아래 풀밭, 파랗게 서 있는 통을 찾아보세요.",
     "line": "파란 물병이에요. 목마를 때 마셔요."
    },
    {
     "key": "rabbit",
     "name": "하얀 토끼",
     "x": 91,
     "y": 38,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 덤불 속, 긴 귀 두 개를 찾아보세요.",
     "line": "하얀 토끼예요. 덤불에서 빼꼼 보고 있어요."
    },
    {
     "key": "butterfly",
     "name": "주황 나비",
     "x": 11,
     "y": 34,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "왼쪽 꽃밭 위, 주황 날개를 팔랑이는 친구를 찾아보세요.",
     "line": "주황 나비예요. 꽃 사이를 날고 있어요."
    },
    {
     "key": "shell",
     "name": "분홍 조개",
     "x": 36,
     "y": 93,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "아래쪽 풀밭, 부채처럼 펼쳐진 분홍빛을 찾아보세요. 하나뿐이에요.",
     "line": "분홍 조개예요. 풀밭에 살짝 놓여 있어요."
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "🪁",
    "x": 76,
    "y": 80,
    "r": 11.0,
    "prompt": "연꼬리 리본을 살짝 눌러 보세요. 색 하나를 모아요.",
    "success": "리본을 모았어요 — 파랑 리본",
    "fragment": "파랑 리본"
   },
   "aspect": [
    1008,
    760
   ],
   "hero": {
    "name": "지호와 연",
    "cx": 76,
    "cy": 80
   }
  },
  {
   "id": "waiting_kite_p3",
   "title": "잎사귀가 먼저 알았어요",
   "image": "themes/waiting_kite/p3.jpg",
   "story": [
    "그때 나뭇잎이 살랑살랑 흔들렸어요. 바람이 오는 소리였지요.",
    "지호는 줄을 잡고 달리기 시작했어요. 연이 조금씩, 조금씩 떠올랐어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 바람이 도착했네요.",
   "items": [
    {
     "key": "bench",
     "name": "나무 벤치",
     "x": 13,
     "y": 58,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 나무 아래, 앉을 수 있는 나무 의자를 찾아보세요.",
     "line": "나무 벤치예요. 쉬어 가기 좋아요."
    },
    {
     "key": "umbrella",
     "name": "빨간 우산",
     "x": 9,
     "y": 72,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 아래, 접혀서 기대어 선 빨간 것을 찾아보세요.",
     "line": "빨간 우산이에요. 오늘은 펼 일이 없네요."
    },
    {
     "key": "squirrel",
     "name": "갈색 다람쥐",
     "x": 91,
     "y": 18,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 위 나뭇가지, 복슬복슬한 꼬리를 찾아보세요.",
     "line": "갈색 다람쥐예요. 가지 위에서 구경 중이에요."
    },
    {
     "key": "purple_flowers",
     "name": "보라 꽃무리",
     "x": 92,
     "y": 80,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 아래, 보랏빛 얼굴들이 모인 곳을 찾아보세요.",
     "line": "보라 꽃무리예요. 바람에 살랑거려요."
    },
    {
     "key": "feather",
     "name": "작은 파란 깃털",
     "x": 47,
     "y": 93,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "아래쪽 풀밭, 가볍게 누운 파란 조각을 찾아보세요. 하나뿐이에요.",
     "line": "작은 파란 깃털이에요. 바람이 놓고 갔나 봐요."
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "🪁",
    "x": 73,
    "y": 40,
    "r": 11.0,
    "prompt": "연꼬리 리본을 살짝 눌러 보세요. 색 하나를 모아요.",
    "success": "리본을 모았어요 — 초록 리본",
    "fragment": "초록 리본"
   },
   "aspect": [
    1008,
    760
   ],
   "hero": {
    "name": "지호와 연",
    "cx": 73,
    "cy": 40
   }
  },
  {
   "id": "waiting_kite_p4",
   "title": "기다림이 날개가 되는 날",
   "image": "themes/waiting_kite/p4.jpg",
   "story": [
    "연은 하늘 높이 올라 네 가지 색 리본을 펄럭였어요. 지호의 웃음도 함께 날아올랐지요.",
    "기다리는 시간은 멈춘 시간이 아니었어요. 날아오를 준비를 하는 시간이었어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 연이 하늘에 닿았네요.",
   "items": [
    {
     "key": "sunflower",
     "name": "노란 해바라기",
     "x": 10,
     "y": 72,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 아래, 해처럼 크고 노란 얼굴을 찾아보세요.",
     "line": "노란 해바라기예요. 해를 닮았어요."
    },
    {
     "key": "bicycle",
     "name": "빨간 자전거",
     "x": 82,
     "y": 90,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "오른쪽 아래 풀밭, 바퀴 두 개가 누운 빨간 것을 찾아보세요.",
     "line": "빨간 자전거예요. 풀밭에 쉬고 있어요."
    },
    {
     "key": "frog",
     "name": "초록 개구리",
     "x": 40,
     "y": 85,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "아래쪽 물웅덩이 옆, 초록 친구를 찾아보세요.",
     "line": "초록 개구리예요. 물가를 지키고 있어요."
    },
    {
     "key": "cat",
     "name": "주황 고양이",
     "x": 95,
     "y": 70,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 울타리 뒤, 주황 얼굴을 찾아보세요.",
     "line": "주황 고양이예요. 울타리 뒤에서 보고 있어요."
    },
    {
     "key": "bell",
     "name": "작은 은색 종",
     "x": 94,
     "y": 50,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "오른쪽 울타리 기둥 위, 매달린 작은 은빛을 찾아보세요. 하나뿐이에요.",
     "line": "작은 은색 종이에요. 바람이 불면 딸랑거려요."
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "🪁",
    "x": 72,
    "y": 32,
    "r": 11.0,
    "prompt": "연꼬리 리본을 살짝 눌러 보세요. 색 하나를 모아요.",
    "success": "리본을 모았어요 — 보라 리본",
    "fragment": "보라 리본"
   },
   "aspect": [
    1008,
    760
   ],
   "hero": {
    "name": "지호와 연",
    "cx": 72,
    "cy": 32
   }
  }
 ],
 "audioNote": "BGM: AI 음악도구(music CLI)로 새로 생성한 연주곡(보컬 없음, 60.000초, 모노 44.1kHz 96kbps, -19.5 LUFS, 도입 무음 0, 2초 페이드 인/아웃). 성우: f SunHiNeural · m InJoonNeural(-4%)."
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
