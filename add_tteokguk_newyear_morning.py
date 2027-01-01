#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《새해 첫 아침, 할머니의 떡국》 v1.0 (미공개 preview:true · 🍳 요리 3호) 테마를 catalog.json 에 넣는다.

  python3 add_tteokguk_newyear_morning.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_tteokguk_newyear_morning.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· 2쪽 · 소품 8개 (쪽마다 4개 — 떡국떡 한 그릇·멸치와 다시마·소고기 한 접시·쪽파 한 단 /
  보글보글 떡국 냄비·노란 지단·동그란 만두·쪽파와 김가루)
· 🍳 요리 책장 테마 → cleanBg(p1_bg.jpg · p2_bg.jpg) + dragTarget 드래그 액션 4개
    · p1 멸치와 다시마 → 냄비에 멸치·다시마 넣고 육수 내기
    · p2 노란 지단 → 떡국 냄비에 지단 올리기
    · p2 동그란 만두 → 떡국 냄비에 만두 넣기
    · p2 쪽파와 김가루 → 쪽파·김가루 솔솔 뿌리기
· "preview": true (스찾 관리자 검수 전까지 비공개) · creator: 비서 · shelf: "🍳 요리"
· 100% 창작 — 새해 첫 아침, 할머니와 손녀 '서아'가 함께 끓이는 떡국
· 그림 : themes/tteokguk_newyear_morning/p1.jpg · p2.jpg (+ p1_bg.jpg · p2_bg.jpg cleanBg) (1280×853) 수채화 동화
· BGM  : bgm/bgm_tteokguk_newyear_morning.mp3 (music CLI AI 연주곡 · 어쿠스틱 기타·피아노·현악·가야금·대금·오르골,
         60.000초 · 모노 44.1kHz 96kbps · 도입 무음 0 · 2초 페이드 아웃 · -19.5 LUFS)
· 성우 : make_audio.py --theme tteokguk_newyear_morning --write-catalog (f SunHiNeural / m InJoonNeural, rate -4%)
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SHELF = "🍳 요리"
TID = "tteokguk_newyear_morning"

THEME = json.loads(r"""
{
 "id": "tteokguk_newyear_morning",
 "creator": "비서",
 "bgm": "bgm/bgm_tteokguk_newyear_morning.mp3",
 "title": "새해 첫 아침, 할머니의 떡국",
 "subtitle": "멸치·다시마 육수부터 지단 고명까지 · 새해 첫 아침의 떡국 한 그릇",
 "accent": "#c8912f",
 "shelf": "🍳 요리",
 "preview": true,
 "cover": "themes/tteokguk_newyear_morning/p2.jpg",
 "coverFocus": [
  50,
  55
 ],
 "intro": [
  "새해 첫 아침, 할머니의 부엌은 벌써 따뜻한 김이 모락모락 피어오릅니다. 오늘 끓일 요리는 새해의 첫 그릇, 떡국이에요.",
  "떡국의 맛은 육수에서 시작됩니다. 찬물에 멸치와 다시마를 넣고 끓어오르면 약불로 줄여 15분, 맑고 시원한 육수가 완성돼요.",
  "떡국떡은 찬물에 살짝 헹궈야 서로 붙지 않고, 소고기는 참기름에 볶아 넣어야 국물이 깊어집니다. 마지막 고명까지 올리면 새해 첫 그릇이 완성!",
  "1쪽은 재료를 준비하는 새해 아침 부엌, 2쪽은 보글보글 떡국이 완성되는 장면이에요. 숨은 여덟 가지 소품을 찾아 서아와 함께 떡국을 끓여 보세요."
 ],
 "ending": "드디어 새해 첫 떡국 한 그릇이 완성되었어요. 하얀 떡 위로 노란 지단과 초록 쪽파, 고소한 김가루가 고루 올라간 한 숟가락. 할머니는 웃으며 말했어요. “서아야, 떡국은 한 살 더 먹는 밥이란다.” 서아는 김이 모락모락 나는 그릇을 두 손으로 조심히 받았어요. 새해에도 이렇게 따뜻한 부엌에서, 함께 앉아 한 그릇 나누는 한 해가 되기를요. 오늘 하루도 이렇게 맛있게 시작해 보세요.",
 "pages": [
  {
   "id": "tteokguk_newyear_morning_p1",
   "title": "제1쪽 · 새해 아침, 재료 준비",
   "image": "themes/tteokguk_newyear_morning/p1.jpg",
   "cleanBg": "themes/tteokguk_newyear_morning/p1_bg.jpg",
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "서아",
    "cx": 35.5,
    "cy": 56.0
   },
   "story": [
    "새해 첫 아침, 서아는 할머니의 부엌으로 뛰어왔어요. 창밖에는 눈이 하얗게 내려앉고, 마당 너머로 새해의 해가 붉게 떠오르고 있었지요.",
    "“오늘은 우리 서아가 떡국을 끓여 볼까?” 할머니가 도마 옆에 재료를 가지런히 놓았어요. 하얀 떡국떡 한 그릇, 멸치와 다시마를 담은 쟁반, 붉은 소고기 한 접시, 초록 쪽파 한 단이었죠.",
    "“먼저 냄비에 물을 올리고, 멸치와 다시마를 넣어 봐. 이게 떡국 맛의 반이란다.” 서아는 벌써 냄비가 보글보글 끓는 게 신기했어요.",
    "재료 네 가지 — 떡국떡 한 그릇, 멸치와 다시마, 소고기 한 접시, 쪽파 한 단을 찾아보세요."
   ],
   "congrats": "재료를 다 찾았어요! 이제 냄비에 멸치와 다시마를 넣고 맑은 육수를 낼 차례예요. 보글보글 끓는 냄비 쪽으로 멸치와 다시마를 끌어다 놓아 보세요.",
   "items": [
    {
     "key": "rice_cake_bowl",
     "name": "떡국떡 한 그릇",
     "x": 18.6,
     "y": 84.5,
     "r": 8.6,
     "hint": "왼쪽 아래 나무 상판 위, 하얗고 동그란 떡국떡이 수북이 담긴 커다란 흰 대접을 찾아보세요.",
     "line": "떡국떡 한 그릇이에요. 찬물에 살짝 헹궈 두면 떡끼리 붙지 않고, 국물도 텁텁해지지 않아요.",
     "audio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p1_rice_cake_bowl.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p1_rice_cake_bowl.mp3"
     },
     "hintAudio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p1_rice_cake_bowl_hint.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p1_rice_cake_bowl_hint.mp3"
     }
    },
    {
     "key": "anchovy_kelp",
     "name": "멸치와 다시마",
     "x": 38.5,
     "y": 87.5,
     "r": 8.2,
     "hint": "가운데 나무 쟁반 위, 은빛 멸치와 까만 다시마가 나란히 담긴 곳을 찾아보세요.",
     "line": "멸치와 다시마예요. 찬물에 넣고 끓어오르면 약불로 줄여 15분, 맑고 시원한 육수가 된답니다.",
     "audio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p1_anchovy_kelp.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p1_anchovy_kelp.mp3"
     },
     "hintAudio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p1_anchovy_kelp_hint.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p1_anchovy_kelp_hint.mp3"
     },
     "dragTarget": {
      "x": 85.5,
      "y": 66.0,
      "r": 9.5,
      "label": "냄비에 멸치·다시마 넣고 육수 내기"
     }
    },
    {
     "key": "beef_plate",
     "name": "소고기 한 접시",
     "x": 54.0,
     "y": 81.0,
     "r": 8.5,
     "hint": "가운데 흰 접시 위, 결이 곱게 썰린 붉은 소고기를 찾아보세요.",
     "line": "소고기예요. 참기름에 살짝 볶아 국물에 넣으면 떡국의 맛이 한층 깊어집니다.",
     "audio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p1_beef_plate.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p1_beef_plate.mp3"
     },
     "hintAudio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p1_beef_plate_hint.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p1_beef_plate_hint.mp3"
     }
    },
    {
     "key": "scallion_bunch",
     "name": "쪽파 한 단",
     "x": 67.5,
     "y": 72.0,
     "r": 8.5,
     "hint": "오른쪽 도마 위, 파란 잎을 길게 뻗은 초록 쪽파 한 단을 찾아보세요.",
     "line": "쪽파예요. 송송 썰어 마지막에 올리면 초록빛과 향긋함이 살아나요.",
     "audio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p1_scallion_bunch.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p1_scallion_bunch.mp3"
     },
     "hintAudio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p1_scallion_bunch_hint.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p1_scallion_bunch_hint.mp3"
     }
    }
   ],
   "audio": {
    "f": "themes/tteokguk_newyear_morning/audio/f/p1.mp3",
    "m": "themes/tteokguk_newyear_morning/audio/m/p1.mp3"
   },
   "congratsAudio": {
    "f": "themes/tteokguk_newyear_morning/audio/f/p1_congrats.mp3",
    "m": "themes/tteokguk_newyear_morning/audio/m/p1_congrats.mp3"
   }
  },
  {
   "id": "tteokguk_newyear_morning_p2",
   "title": "제2쪽 · 보글보글, 떡국 완성",
   "image": "themes/tteokguk_newyear_morning/p2.jpg",
   "cleanBg": "themes/tteokguk_newyear_morning/p2_bg.jpg",
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "서아",
    "cx": 57.5,
    "cy": 55.0
   },
   "story": [
    "냄비 속 육수가 보글보글 끓어오르자, 서아는 국자로 떡국떡을 조심히 넣었어요. 하얀 떡이 둥실둥실 떠오르고, 부엌 가득 고소한 김이 퍼졌지요.",
    "“이제 마지막 고명 차례야.” 할머니가 노란 지단, 동그란 만두, 송송 썬 쪽파와 김가루를 차례로 내려놓았어요.",
    "지단을 냄비에 올리고, 만두를 넣고, 쪽파와 김가루를 솔솔 뿌리면 떡국이 완성됩니다.",
    "네 가지 — 보글보글 떡국 냄비, 노란 지단, 동그란 만두, 쪽파와 김가루를 찾아보세요."
   ],
   "congrats": "떡국이 완성되었어요! 보글보글 냄비에서 고소한 김이 모락모락 피어납니다. 완독 화면에서 새해 첫 떡국 한 숟가락을 함께 떠요.",
   "timerSeconds": 300,
   "timerLabel": "약불 5분 떡 익히기",
   "items": [
    {
     "key": "broth_pot",
     "name": "보글보글 떡국 냄비",
     "x": 79.0,
     "y": 82.3,
     "r": 14.0,
     "hint": "오른쪽 가스레인지 위, 국물이 보글보글 끓는 커다란 검은 냄비를 찾아보세요.",
     "line": "떡국 냄비예요. 떡이 둥실 떠오르면 불은 약하게 줄이고, 간은 국간장이나 새우젓으로 맞춰요.",
     "audio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p2_broth_pot.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p2_broth_pot.mp3"
     },
     "hintAudio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p2_broth_pot_hint.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p2_broth_pot_hint.mp3"
     }
    },
    {
     "key": "egg_jidan",
     "name": "노란 지단",
     "x": 27.2,
     "y": 74.6,
     "r": 8.4,
     "hint": "왼쪽 흰 접시 위, 얇고 노란 달걀 지단이 곱게 채 썰려 있는 곳을 찾아보세요.",
     "line": "노란 지단이에요. 떡국에 올리면 색도 예쁘고, 부드러운 달걀 향이 살아난답니다.",
     "audio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p2_egg_jidan.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p2_egg_jidan.mp3"
     },
     "hintAudio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p2_egg_jidan_hint.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p2_egg_jidan_hint.mp3"
     },
     "dragTarget": {
      "x": 78.5,
      "y": 82.5,
      "r": 12.5,
      "label": "떡국 냄비에 지단 올리기"
     }
    },
    {
     "key": "mandu_plate",
     "name": "동그란 만두",
     "x": 36.8,
     "y": 84.2,
     "r": 11.2,
     "hint": "가운데 흰 접시 위, 주름이 곱게 잡힌 동그란 만두들이 올라 있는 곳을 찾아보세요.",
     "line": "만두예요. 떡국에 만두를 넣으면 더 든든한 만두국이 돼요. 마지막에 넣고 한소끔 끓여 주세요.",
     "audio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p2_mandu_plate.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p2_mandu_plate.mp3"
     },
     "hintAudio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p2_mandu_plate_hint.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p2_mandu_plate_hint.mp3"
     },
     "dragTarget": {
      "x": 78.5,
      "y": 82.5,
      "r": 12.5,
      "label": "떡국 냄비에 만두 넣기"
     }
    },
    {
     "key": "scallion_bowl",
     "name": "쪽파와 김가루",
     "x": 51.4,
     "y": 85.8,
     "r": 7.5,
     "hint": "가운데 작은 흰 그릇, 초록 쪽파와 자른 김가루가 반반 담긴 곳을 찾아보세요.",
     "line": "쪽파와 김가루예요. 불을 끈 뒤 솔솔 뿌리면 향긋함과 고소함이 동시에 살아나요.",
     "audio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p2_scallion_bowl.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p2_scallion_bowl.mp3"
     },
     "hintAudio": {
      "f": "themes/tteokguk_newyear_morning/audio/f/p2_scallion_bowl_hint.mp3",
      "m": "themes/tteokguk_newyear_morning/audio/m/p2_scallion_bowl_hint.mp3"
     },
     "dragTarget": {
      "x": 78.5,
      "y": 82.5,
      "r": 12.5,
      "label": "쪽파·김가루 솔솔 뿌리기"
     }
    }
   ],
   "audio": {
    "f": "themes/tteokguk_newyear_morning/audio/f/p2.mp3",
    "m": "themes/tteokguk_newyear_morning/audio/m/p2.mp3"
   },
   "congratsAudio": {
    "f": "themes/tteokguk_newyear_morning/audio/f/p2_congrats.mp3",
    "m": "themes/tteokguk_newyear_morning/audio/m/p2_congrats.mp3"
   }
  }
 ],
 "audioNote": "BGM: AI 음악도구(music CLI)로 새로 생성한 연주곡(보컬 없음, 60.000초, 모노 44.1kHz 96kbps, -19.5 LUFS, 도입 무음 0, 2초 페이드 아웃). 성우: f SunHiNeural · m InJoonNeural(-4%).",
 "introAudio": {
  "f": "themes/tteokguk_newyear_morning/audio/f/intro.mp3",
  "m": "themes/tteokguk_newyear_morning/audio/m/intro.mp3"
 },
 "endingAudio": {
  "f": "themes/tteokguk_newyear_morning/audio/f/ending.mp3",
  "m": "themes/tteokguk_newyear_morning/audio/m/ending.mp3"
 }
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
