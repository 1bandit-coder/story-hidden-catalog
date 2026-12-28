#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《Hello, 아기 새야》(🗣️ 영포극복 1호 · 미공개 preview:true) 테마를 catalog.json 에 넣는다.

  python3 add_hello_baby_bird.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_hello_baby_bird.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· 뮤즈 작품(work/hello_baby_bird_v1) 편입 — 4쪽 · 소품 20개 (쪽당 5개: 쉬운 2 + 숨김 2 + 고난도 1)
· "preview": true (스찾 관리자 검수 전까지 비공개)
· shelf: "🗣️ 영포극복" — shelves 문자열 배열에 "📐 수포극복" 바로 다음으로 신설 (객체 금지)
· 비표준 키 정리: 소품 difficulty 제거, audioNote 제거 · game / soul / version / 페이지 game·hero·aspect 는 보존
· 그림 : themes/hello_baby_bird/cover.jpg · p1.jpg ~ p4.jpg (1280×864)
· BGM  : bgm/bgm_hello_baby_bird.mp3 (music CLI AI 연주곡 — 핑거스타일 어쿠스틱 기타·펠트 피아노·플루트·글로켄슈필·앰비언스,
         60.000초 · 모노 44.1kHz 96kbps · 도입부 무음 0 · 끝 2초 페이드 아웃 · -19.5 LUFS · TP -1.98 dBFS · LRA 9.4 LU)
· 성우 음원 100개(남 InJoonNeural / 여 SunHiNeural) 경로는 THEME 에 포함
  — 새로 만들려면 `python3 make_audio.py --theme hello_baby_bird --write-catalog`
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SHELF = "🗣️ 영포극복"
AFTER_SHELF = "📐 수포극복"
TID = "hello_baby_bird"

THEME = json.loads(r"""
{
 "id": "hello_baby_bird",
 "title": "Hello, 아기 새야",
 "subtitle": "영어 네 마디로 마음을 건네는 길",
 "shelf": "🗣️ 영포극복",
 "preview": true,
 "accent": "#2e7d6b",
 "cover": "themes/hello_baby_bird/cover.jpg",
 "coverFocus": [
  50,
  45
 ],
 "bgm": "bgm/bgm_hello_baby_bird.mp3",
 "intro": [
  "하루는 영어가 무서웠어요. 틀리면 어쩌나, 입이 먼저 굳어 버렸지요.",
  "그런데 아침 숲에서, 영어만 하는 하늘색 아기 새를 만났어요."
 ],
 "ending": "집에 돌아온 하루는 거울 앞에서 네 마디를 다시 말해 보았어요. Hello, Please, Thank you, See you. 영어는 무서운 시험이 아니라, 마음을 건네는 다리였어요. 틀려도 괜찮아요. 한마디면, 시작이니까요.",
 "game": {
  "name": "영어 말풍선 모으기",
  "stamps": 4,
  "rule": "쪽마다 아기 새를 터치하면 말풍선 카드가 열리며 영어 한마디를 모은다. 누르지 않고 넘겨도 이야기는 그대로이며, 조작한 독자만 주인공이 된다.",
  "reward": "Hello! Please. Thank you. See you!",
  "fragments": [
   "Hello!",
   "Please.",
   "Thank you.",
   "See you!"
  ]
 },
 "version": 1.0,
 "soul": {
  "theme": "영어는 시험이 아니라 마음을 건네는 다리다. 틀려도 괜찮고, 한마디면 시작된다.",
  "reading": {
   "child": "영어 네 마디를 이야기로 익히는 용기",
   "adult": "틀릴까 봐 입을 닫았던 사람에게, 한마디면 시작된다는 위로"
  },
  "fragments": [
   {
    "page": 1,
    "fragment": "Hello!",
    "meaning": "안녕!"
   },
   {
    "page": 2,
    "fragment": "Please.",
    "meaning": "부탁해요."
   },
   {
    "page": 3,
    "fragment": "Thank you.",
    "meaning": "고마워요."
   },
   {
    "page": 4,
    "fragment": "See you!",
    "meaning": "또 만나요!"
   }
  ],
  "fullSentence": "Hello! Please. Thank you. See you!"
 },
 "pages": [
  {
   "id": "hello_baby_bird_p1",
   "title": "아침 숲에서 만난 인사",
   "image": "themes/hello_baby_bird/p1.jpg",
   "story": [
    "아침 숲을 걷던 하루는 그루터기 위에서 작은 소리를 들었어요. “Hello!” 하늘색 아기 새가 하루를 보고 있었지요.",
    "하루는 영어가 무서워 입이 떨어지지 않았어요. 그래도 손을 흔들며 작게 따라 말했어요. “Hello!” 아기 새가 폴짝 뛰며 웃었어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 첫 인사를 건넸네요.",
   "items": [
    {
     "key": "mushroom",
     "name": "빨간 버섯",
     "x": 9.5,
     "y": 74,
     "r": 6.0,
     "hint": "왼쪽 앞쪽, 하얀 점이 콕콕 박힌 빨간 지붕을 찾아보세요.",
     "line": "빨간 버섯이에요. 숲의 작은 우산 같아요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p1_mushroom.mp3",
      "m": "themes/hello_baby_bird/audio/m/p1_mushroom.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p1_mushroom_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p1_mushroom_hint.mp3"
     }
    },
    {
     "key": "carrot",
     "name": "주황 당근",
     "x": 90.5,
     "y": 55,
     "r": 6.0,
     "hint": "오른쪽 바구니 안에서 길쭉하게 솟은 주황빛을 찾아보세요.",
     "line": "주황 당근이에요. 바구니에서 쑥 솟아 있어요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p1_carrot.mp3",
      "m": "themes/hello_baby_bird/audio/m/p1_carrot.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p1_carrot_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p1_carrot_hint.mp3"
     }
    },
    {
     "key": "purple_flower",
     "name": "보라 꽃",
     "x": 68.5,
     "y": 44.5,
     "r": 4.5,
     "hint": "아기 새 오른쪽, 노란 가운데를 가진 보랏빛 얼굴을 찾아보세요.",
     "line": "보라 꽃이에요. 아기 새 옆에서 인사를 거들어요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p1_purple_flower.mp3",
      "m": "themes/hello_baby_bird/audio/m/p1_purple_flower.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p1_purple_flower_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p1_purple_flower_hint.mp3"
     }
    },
    {
     "key": "frog",
     "name": "초록 개구리",
     "x": 74.5,
     "y": 90,
     "r": 4.5,
     "hint": "오른쪽 아래 물가에, 잎 뒤에서 얼굴만 내민 친구를 찾아보세요.",
     "line": "초록 개구리예요. 물가에서 빼꼼 보고 있어요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p1_frog.mp3",
      "m": "themes/hello_baby_bird/audio/m/p1_frog.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p1_frog_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p1_frog_hint.mp3"
     }
    },
    {
     "key": "silver_key",
     "name": "작은 은색 열쇠",
     "x": 48.5,
     "y": 91.5,
     "r": 3.5,
     "hint": "아래쪽 풀밭, 반짝이는 작은 고리를 찾아보세요. 하나뿐이에요.",
     "line": "작은 은색 열쇠예요. 오늘 길의 첫 열쇠네요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p1_silver_key.mp3",
      "m": "themes/hello_baby_bird/audio/m/p1_silver_key.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p1_silver_key_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p1_silver_key_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "🗣️",
    "x": 57.5,
    "y": 48.5,
    "r": 11.0,
    "prompt": "아기 새를 살짝 눌러 보세요. 말풍선이 열려요.",
    "success": "영어 한마디를 모았어요 — ‘Hello!’ (안녕!)",
    "fragment": "Hello!"
   },
   "aspect": [
    1280,
    864
   ],
   "hero": {
    "name": "하루와 아기 새",
    "cx": 57.5,
    "cy": 48.5
   },
   "audio": {
    "f": "themes/hello_baby_bird/audio/f/p1.mp3",
    "m": "themes/hello_baby_bird/audio/m/p1.mp3"
   },
   "congratsAudio": {
    "f": "themes/hello_baby_bird/audio/f/p1_congrats.mp3",
    "m": "themes/hello_baby_bird/audio/m/p1_congrats.mp3"
   }
  },
  {
   "id": "hello_baby_bird_p2",
   "title": "개울 앞에서 내민 손",
   "image": "themes/hello_baby_bird/p2.jpg",
   "story": [
    "개울 앞에 서자 아기 새가 하루를 올려다보며 말했어요. “Please.” 건너게 도와달라는 부탁이었지요.",
    "하루는 두 손을 내밀어 아기 새를 조심히 안았어요. 부탁하는 말은, 손을 내미는 용기와 함께 건너는 말이었어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 개울을 건넜네요.",
   "items": [
    {
     "key": "duck_tube",
     "name": "노란 오리 튜브",
     "x": 21.5,
     "y": 51,
     "r": 6.0,
     "hint": "왼쪽 물 위에 동동 떠 있는 노란 친구를 찾아보세요.",
     "line": "노란 오리 튜브예요. 물 위에서 둥둥 떠 있어요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p2_duck_tube.mp3",
      "m": "themes/hello_baby_bird/audio/m/p2_duck_tube.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p2_duck_tube_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p2_duck_tube_hint.mp3"
     }
    },
    {
     "key": "apple",
     "name": "빨간 사과",
     "x": 87.5,
     "y": 45.5,
     "r": 6.0,
     "hint": "오른쪽 바위 위, 동그랗고 빨간 열매를 찾아보세요.",
     "line": "빨간 사과예요. 바위 위에 얌전히 앉아 있어요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p2_apple.mp3",
      "m": "themes/hello_baby_bird/audio/m/p2_apple.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p2_apple_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p2_apple_hint.mp3"
     }
    },
    {
     "key": "shell",
     "name": "분홍 조개",
     "x": 81,
     "y": 89.5,
     "r": 4.5,
     "hint": "오른쪽 아래 모래 위, 부채처럼 펼쳐진 분홍빛을 찾아보세요.",
     "line": "분홍 조개예요. 모래 위에서 살짝 빛나요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p2_shell.mp3",
      "m": "themes/hello_baby_bird/audio/m/p2_shell.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p2_shell_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p2_shell_hint.mp3"
     }
    },
    {
     "key": "fish",
     "name": "초록 물고기",
     "x": 61.5,
     "y": 76.5,
     "r": 4.5,
     "hint": "물속에서 헤엄치는 초록 그림자를 찾아보세요.",
     "line": "초록 물고기예요. 발밑을 스르륵 지나가요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p2_fish.mp3",
      "m": "themes/hello_baby_bird/audio/m/p2_fish.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p2_fish_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p2_fish_hint.mp3"
     }
    },
    {
     "key": "blue_button",
     "name": "작은 파란 단추",
     "x": 43,
     "y": 71,
     "r": 3.5,
     "hint": "하루 발밑 돌 위, 구멍이 뚫린 작은 동그라미를 찾아보세요. 하나뿐이에요.",
     "line": "작은 파란 단추예요. 돌 위에 콕 놓여 있어요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p2_blue_button.mp3",
      "m": "themes/hello_baby_bird/audio/m/p2_blue_button.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p2_blue_button_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p2_blue_button_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "🗣️",
    "x": 41,
    "y": 38.5,
    "r": 11.0,
    "prompt": "아기 새를 살짝 눌러 보세요. 말풍선이 열려요.",
    "success": "영어 한마디를 모았어요 — ‘Please.’ (부탁해요.)",
    "fragment": "Please."
   },
   "aspect": [
    1280,
    864
   ],
   "hero": {
    "name": "하루와 아기 새",
    "cx": 41,
    "cy": 38.5
   },
   "audio": {
    "f": "themes/hello_baby_bird/audio/f/p2.mp3",
    "m": "themes/hello_baby_bird/audio/m/p2.mp3"
   },
   "congratsAudio": {
    "f": "themes/hello_baby_bird/audio/f/p2_congrats.mp3",
    "m": "themes/hello_baby_bird/audio/m/p2_congrats.mp3"
   }
  },
  {
   "id": "hello_baby_bird_p3",
   "title": "고마운 마음은 닿아요",
   "image": "themes/hello_baby_bird/p3.jpg",
   "story": [
    "과일나무 아래에서 하루는 아기 새에게 작은 조각을 건넸어요. 아기 새가 고개를 숙이며 말했어요. “Thank you.”",
    "하루도 웃으며 따라 말했어요. “Thank you.” 고마운 마음은 말이 달라도, 눈빛으로 먼저 닿는 것이었어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 마음이 닿았네요.",
   "items": [
    {
     "key": "watermelon",
     "name": "큰 초록 수박",
     "x": 15,
     "y": 80,
     "r": 6.0,
     "hint": "왼쪽 앞쪽, 줄무늬가 있는 커다란 동그라미를 찾아보세요.",
     "line": "큰 초록 수박이에요. 여름이 통째로 앉아 있어요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p3_watermelon.mp3",
      "m": "themes/hello_baby_bird/audio/m/p3_watermelon.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p3_watermelon_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p3_watermelon_hint.mp3"
     }
    },
    {
     "key": "pumpkin",
     "name": "주황 호박",
     "x": 88,
     "y": 80,
     "r": 6.0,
     "hint": "오른쪽 앞쪽, 골이 진 커다란 주황빛을 찾아보세요.",
     "line": "주황 호박이에요. 햇살을 잔뜩 머금었어요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p3_pumpkin.mp3",
      "m": "themes/hello_baby_bird/audio/m/p3_pumpkin.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p3_pumpkin_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p3_pumpkin_hint.mp3"
     }
    },
    {
     "key": "grapes",
     "name": "보라 포도송이",
     "x": 81,
     "y": 50.5,
     "r": 4.5,
     "hint": "가판대 오른쪽 기둥 옆, 잎에 반쯤 가려진 보랏빛 알들을 찾아보세요.",
     "line": "보라 포도송이예요. 잎 뒤에서 빼꼼 보여요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p3_grapes.mp3",
      "m": "themes/hello_baby_bird/audio/m/p3_grapes.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p3_grapes_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p3_grapes_hint.mp3"
     }
    },
    {
     "key": "squirrel",
     "name": "갈색 다람쥐",
     "x": 17.5,
     "y": 21,
     "r": 4.5,
     "hint": "왼쪽 나무줄기 뒤에서 얼굴을 내민 친구를 찾아보세요.",
     "line": "갈색 다람쥐예요. 나무 뒤에서 구경 중이에요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p3_squirrel.mp3",
      "m": "themes/hello_baby_bird/audio/m/p3_squirrel.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p3_squirrel_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p3_squirrel_hint.mp3"
     }
    },
    {
     "key": "gold_bell",
     "name": "작은 금색 종",
     "x": 69.5,
     "y": 9,
     "r": 3.5,
     "hint": "위쪽 잎사귀 사이, 반짝이는 작은 종 모양을 찾아보세요. 하나뿐이에요.",
     "line": "작은 금색 종이에요. 잎 사이에서 딸랑일 것 같아요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p3_gold_bell.mp3",
      "m": "themes/hello_baby_bird/audio/m/p3_gold_bell.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p3_gold_bell_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p3_gold_bell_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "🗣️",
    "x": 54.5,
    "y": 60,
    "r": 11.0,
    "prompt": "아기 새를 살짝 눌러 보세요. 말풍선이 열려요.",
    "success": "영어 한마디를 모았어요 — ‘Thank you.’ (고마워요.)",
    "fragment": "Thank you."
   },
   "aspect": [
    1280,
    864
   ],
   "hero": {
    "name": "하루와 아기 새",
    "cx": 54.5,
    "cy": 60
   },
   "audio": {
    "f": "themes/hello_baby_bird/audio/f/p3.mp3",
    "m": "themes/hello_baby_bird/audio/m/p3.mp3"
   },
   "congratsAudio": {
    "f": "themes/hello_baby_bird/audio/f/p3_congrats.mp3",
    "m": "themes/hello_baby_bird/audio/m/p3_congrats.mp3"
   }
  },
  {
   "id": "hello_baby_bird_p4",
   "title": "또 만나자는 약속",
   "image": "themes/hello_baby_bird/p4.jpg",
   "story": [
    "노을이 질 무렵, 아기 새는 큰 나무 위 둥지로 날아올랐어요. 그러고는 하루를 내려다보며 말했어요. “See you!”",
    "하루는 손을 크게 흔들었어요. “See you!” 헤어지는 말이 아니라, 또 만나자는 약속이었어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 약속을 모았네요.",
   "items": [
    {
     "key": "pink_ribbon",
     "name": "분홍 리본",
     "x": 19,
     "y": 58,
     "r": 6.0,
     "hint": "왼쪽 나무줄기에 크게 묶인 분홍 매듭을 찾아보세요.",
     "line": "분홍 리본이에요. 나무가 선물처럼 묶여 있어요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p4_pink_ribbon.mp3",
      "m": "themes/hello_baby_bird/audio/m/p4_pink_ribbon.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p4_pink_ribbon_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p4_pink_ribbon_hint.mp3"
     }
    },
    {
     "key": "white_feather",
     "name": "하얀 깃털",
     "x": 75,
     "y": 89,
     "r": 6.0,
     "hint": "오른쪽 아래 풀밭에 길게 누운 하얀빛을 찾아보세요.",
     "line": "하얀 깃털이에요. 아기 새가 남긴 인사 같아요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p4_white_feather.mp3",
      "m": "themes/hello_baby_bird/audio/m/p4_white_feather.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p4_white_feather_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p4_white_feather_hint.mp3"
     }
    },
    {
     "key": "star_leaf",
     "name": "노란 별 모양 잎",
     "x": 58.5,
     "y": 19,
     "r": 4.5,
     "hint": "둥지 뒤 잎사귀 사이, 별처럼 뾰족한 노란빛을 찾아보세요.",
     "line": "노란 별 모양 잎이에요. 둥지 뒤에서 반짝여요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p4_star_leaf.mp3",
      "m": "themes/hello_baby_bird/audio/m/p4_star_leaf.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p4_star_leaf_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p4_star_leaf_hint.mp3"
     }
    },
    {
     "key": "caterpillar",
     "name": "초록 애벌레",
     "x": 10.5,
     "y": 37.5,
     "r": 4.5,
     "hint": "왼쪽 잎 아래, 줄무늬 몸을 숨긴 작은 친구를 찾아보세요.",
     "line": "초록 애벌레예요. 잎 아래에서 꿈틀거려요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p4_caterpillar.mp3",
      "m": "themes/hello_baby_bird/audio/m/p4_caterpillar.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p4_caterpillar_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p4_caterpillar_hint.mp3"
     }
    },
    {
     "key": "purple_bead",
     "name": "작은 보라 구슬",
     "x": 54.5,
     "y": 30,
     "r": 3.5,
     "hint": "둥지 가장자리, 반짝이는 작은 보랏빛 점을 찾아보세요. 하나뿐이에요.",
     "line": "작은 보라 구슬이에요. 둥지에서 보물처럼 빛나요.",
     "audio": {
      "f": "themes/hello_baby_bird/audio/f/p4_purple_bead.mp3",
      "m": "themes/hello_baby_bird/audio/m/p4_purple_bead.mp3"
     },
     "hintAudio": {
      "f": "themes/hello_baby_bird/audio/f/p4_purple_bead_hint.mp3",
      "m": "themes/hello_baby_bird/audio/m/p4_purple_bead_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "🗣️",
    "x": 42.5,
    "y": 27,
    "r": 11.0,
    "prompt": "아기 새를 살짝 눌러 보세요. 말풍선이 열려요.",
    "success": "영어 한마디를 모았어요 — ‘See you!’ (또 만나요!)",
    "fragment": "See you!"
   },
   "aspect": [
    1280,
    864
   ],
   "hero": {
    "name": "하루와 아기 새",
    "cx": 42.5,
    "cy": 27
   },
   "audio": {
    "f": "themes/hello_baby_bird/audio/f/p4.mp3",
    "m": "themes/hello_baby_bird/audio/m/p4.mp3"
   },
   "congratsAudio": {
    "f": "themes/hello_baby_bird/audio/f/p4_congrats.mp3",
    "m": "themes/hello_baby_bird/audio/m/p4_congrats.mp3"
   }
  }
 ],
 "introAudio": {
  "f": "themes/hello_baby_bird/audio/f/intro.mp3",
  "m": "themes/hello_baby_bird/audio/m/intro.mp3"
 },
 "endingAudio": {
  "f": "themes/hello_baby_bird/audio/f/ending.mp3",
  "m": "themes/hello_baby_bird/audio/m/ending.mp3"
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
    # shelves 는 문자열 배열이어야 한다(객체 {name:...} 금지).
    for i, s in enumerate(shelves):
        if isinstance(s, dict) and s.get("name"):
            shelves[i] = s["name"]
    if SHELF not in shelves:
        if AFTER_SHELF in shelves:
            shelves.insert(shelves.index(AFTER_SHELF) + 1, SHELF)
        else:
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
