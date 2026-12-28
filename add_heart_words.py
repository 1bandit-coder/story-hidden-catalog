#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《마음에 남은 말》 v1.0 (미공개 preview:true) 내면화 동화 1호 테마를 catalog.json 에 넣는다.

  python3 add_heart_words.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_heart_words.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· 4쪽 · 소품 20개 (쪽마다 쉬움 2 + 빼꼼 숨김 2 + 고난도 1)
· "preview": true (스찾 관리자 검수 전까지 비공개)
· shelf: "🌙 내면화 동화" (신설 — catalog shelves 에 문자열로, "🌙 창작 동화" 바로 뒤에 추가 · 객체 금지)
         기존 뮤즈 작품 moonlight_postoffice · inner_warmth_window 의 shelf 도 이 책장으로 옮긴다.
         "🌙 창작 동화" 에 남는 작품이 0편이면 shelves 에서 빈 책장 문자열을 지운다.
· 그림 : themes/heart_words/cover.jpg · p1~p4.jpg (1280×864) 수채화 동화
· BGM  : bgm/bgm_heart_words.mp3 (music CLI AI 연주곡 — 펠트 피아노·스트링 패드·첼로·하프, 보컬 없음,
         60.000초 · 모노 44.1kHz 96kbps · 도입 무음 0 · 끝 2초 페이드 아웃 · -19.5 LUFS · LRA 12.4 LU · TP -1.40 dBFS)
· 성우 : make_audio.py --theme heart_words (f SunHiNeural / m InJoonNeural, rate -4%) · 100개
         ending 성우는 {name} 자리가 빠진 endingFallback 대본을 읽는다.
· 핀 보정 : p2 orange_cat (67, 64) → (70.7, 61.9) r 4.5 (주황 고양이 얼굴 정중앙)
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SHELF = "🌙 내면화 동화"
AFTER_SHELF = "🌙 창작 동화"
TID = "heart_words"
MOVE_IDS = ("moonlight_postoffice", "inner_warmth_window")  # 2026-12-28 사용자 지시: 뮤즈꺼도 책장 옮김

THEME = json.loads(r"""
{
 "id": "heart_words",
 "title": "마음에 남은 말",
 "subtitle": "어른이 되어 스스로 고쳐 쓰는 한마디",
 "shelf": "🌙 내면화 동화",
 "preview": true,
 "accent": "#b07d4f",
 "cover": "themes/heart_words/cover.jpg",
 "coverFocus": [
  50,
  45
 ],
 "bgm": "bgm/bgm_heart_words.mp3",
 "intro": [
  "어떤 말은 오래 마음에 남아요. 그 말이 나 전부는 아닌데도요.",
  "봄이는 그 말을 돌처럼 안고 자랐어요. 그리고 어른이 되어, 스스로 고쳐 쓰기 시작했어요."
 ],
 "ending": "봄이는 돌을 버리지 않았어요. 그 위에 작은 해를 그려 새싹 곁에 놓았지요. {name}의 마음에 남은 말도, 오늘부터 다시 쓸 수 있어요. 그 말은 내 전부가 아니야. 나는 다시 쓸 수 있어.",
 "endingFallback": "봄이는 돌을 버리지 않았어요. 그 위에 작은 해를 그려 새싹 곁에 놓았지요. 마음에 남은 말도, 오늘부터 다시 쓸 수 있어요. 그 말은 내 전부가 아니야. 나는 다시 쓸 수 있어.",
 "endingNotice": "이름을 입력하면 마지막 문장에 이름이 들어가요. 이름은 기기 안에만 기억하고, 건너뛰어도 이야기는 그대로예요.",
 "nameInput": {
  "prompt": "마지막 문장에 넣을 이름을 알려 주세요.",
  "remember": true,
  "skip": true,
  "storage": "local-only",
  "particle": "의(받침 무관)"
 },
 "game": {
  "name": "문장 조각 모으기",
  "stamps": 4,
  "rule": "쪽마다 돌을 한 번 터치하면 문장 조각을 모은다. 누르지 않고 넘겨도 이야기는 그대로이며, 조작한 독자만 주인공이 된다.",
  "reward": "그 말은 내 전부가 아니야. 나는 다시 쓸 수 있어.",
  "fragments": [
   "그 말은",
   "내 전부가",
   "아니야",
   "나는 다시 쓸 수 있어"
  ]
 },
 "pages": [
  {
   "id": "heart_words_p1",
   "title": "지친 저녁의 한마디",
   "image": "themes/heart_words/p1.jpg",
   "story": [
    "봄이는 오늘 그린 그림을 보여 주고 싶었어요. 그런데 엄마 아빠는 긴 하루에 지쳐 소파에 기대어 있었지요.",
    "무심코 흘러나온 한마디가 봄이 마음에 닿았어요. “왜 그것밖에 못 하니.” 그 말은 봄이 전부가 아니었지만, 작은 회색 돌처럼 마음 한쪽에 남았어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 마음의 돌을 보았네요.",
   "items": [
    {
     "key": "red_mug",
     "name": "빨간 머그잔",
     "x": 6,
     "y": 49,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 작은 탁자 위, 동그랗고 빨간 그릇을 찾아보세요.",
     "line": "빨간 머그잔이에요. 저녁의 온기가 남아 있어요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p1_red_mug.mp3",
      "m": "themes/heart_words/audio/m/p1_red_mug.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p1_red_mug_hint.mp3",
      "m": "themes/heart_words/audio/m/p1_red_mug_hint.mp3"
     }
    },
    {
     "key": "yellow_lamp",
     "name": "노란 전등",
     "x": 95,
     "y": 12,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "오른쪽 위, 환하게 빛나는 갓을 찾아보세요.",
     "line": "노란 전등이에요. 방을 따뜻하게 밝혀요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p1_yellow_lamp.mp3",
      "m": "themes/heart_words/audio/m/p1_yellow_lamp.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p1_yellow_lamp_hint.mp3",
      "m": "themes/heart_words/audio/m/p1_yellow_lamp_hint.mp3"
     }
    },
    {
     "key": "blue_train",
     "name": "파란 장난감 기차",
     "x": 63.5,
     "y": 64,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "소파 아래쪽, 바퀴가 달린 파란 친구를 찾아보세요.",
     "line": "파란 장난감 기차예요. 소파 곁에서 쉬고 있어요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p1_blue_train.mp3",
      "m": "themes/heart_words/audio/m/p1_blue_train.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p1_blue_train_hint.mp3",
      "m": "themes/heart_words/audio/m/p1_blue_train_hint.mp3"
     }
    },
    {
     "key": "green_plant",
     "name": "초록 화분",
     "x": 19,
     "y": 33,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "창가 커튼 옆, 잎이 무성한 초록빛을 찾아보세요.",
     "line": "초록 화분이에요. 창가에서 밤을 보고 있어요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p1_green_plant.mp3",
      "m": "themes/heart_words/audio/m/p1_green_plant.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p1_green_plant_hint.mp3",
      "m": "themes/heart_words/audio/m/p1_green_plant_hint.mp3"
     }
    },
    {
     "key": "silver_star",
     "name": "작은 은색 별",
     "x": 61,
     "y": 95,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "아래쪽 마룻바닥, 반짝이는 작은 뾰족한 모양을 찾아보세요. 하나뿐이에요.",
     "line": "작은 은색 별이에요. 바닥에서 조용히 빛나요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p1_silver_star.mp3",
      "m": "themes/heart_words/audio/m/p1_silver_star.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p1_silver_star_hint.mp3",
      "m": "themes/heart_words/audio/m/p1_silver_star_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "🪨",
    "x": 43,
    "y": 77,
    "r": 9.0,
    "prompt": "봄이 손바닥의 돌을 살짝 눌러 보세요.",
    "success": "문장 조각을 모았어요 — ‘그 말은’",
    "fragment": "그 말은"
   },
   "animation": {
    "ambient": "전등 빛이 아주 천천히 호흡하듯 밝아졌다 어두워진다",
    "touch": "돌 둘레에 옅은 빛 고리가 한 번 번진다"
   },
   "aspect": [
    1280,
    864
   ],
   "hero": {
    "name": "봄이",
    "cx": 43,
    "cy": 50
   },
   "audio": {
    "f": "themes/heart_words/audio/f/p1.mp3",
    "m": "themes/heart_words/audio/m/p1.mp3"
   },
   "congratsAudio": {
    "f": "themes/heart_words/audio/f/p1_congrats.mp3",
    "m": "themes/heart_words/audio/m/p1_congrats.mp3"
   }
  },
  {
   "id": "heart_words_p2",
   "title": "무거운 돌을 안고",
   "image": "themes/heart_words/p2.jpg",
   "story": [
    "다음 날, 봄이는 가방을 꼭 안고 벤치에 앉았어요. 친구들이 노는 소리가 멀게 들렸지요.",
    "마음의 돌이 무거워 손을 들기도, 먼저 다가가기도 망설여졌어요. 그래도 봄이는 알고 있었어요. 돌이 무거운 날이, 봄이의 전부인 날은 아니라는 것을요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 망설이는 마음을 보았네요.",
   "items": [
    {
     "key": "red_ball",
     "name": "큰 빨간 공",
     "x": 9.5,
     "y": 78,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 앞쪽 풀밭, 커다란 빨간 동그라미를 찾아보세요.",
     "line": "큰 빨간 공이에요. 풀밭에서 기다리고 있어요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p2_red_ball.mp3",
      "m": "themes/heart_words/audio/m/p2_red_ball.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p2_red_ball_hint.mp3",
      "m": "themes/heart_words/audio/m/p2_red_ball_hint.mp3"
     }
    },
    {
     "key": "striped_kite",
     "name": "줄무늬 연",
     "x": 84,
     "y": 11,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "오른쪽 하늘, 알록달록 꼬리를 단 네모를 찾아보세요.",
     "line": "줄무늬 연이에요. 하늘에서 살랑거려요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p2_striped_kite.mp3",
      "m": "themes/heart_words/audio/m/p2_striped_kite.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p2_striped_kite_hint.mp3",
      "m": "themes/heart_words/audio/m/p2_striped_kite_hint.mp3"
     }
    },
    {
     "key": "orange_cat",
     "name": "주황 고양이",
     "x": 70.7,
     "y": 61.9,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "벤치 뒤쪽, 얼굴을 내민 주황 친구를 찾아보세요.",
     "line": "주황 고양이예요. 벤치 뒤에서 빼꼼 봐요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p2_orange_cat.mp3",
      "m": "themes/heart_words/audio/m/p2_orange_cat.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p2_orange_cat_hint.mp3",
      "m": "themes/heart_words/audio/m/p2_orange_cat_hint.mp3"
     }
    },
    {
     "key": "purple_flower",
     "name": "보라 꽃",
     "x": 92,
     "y": 65,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 덤불 속, 노란 가운데를 가진 보랏빛 얼굴을 찾아보세요.",
     "line": "보라 꽃이에요. 덤불 속에서 인사를 해요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p2_purple_flower.mp3",
      "m": "themes/heart_words/audio/m/p2_purple_flower.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p2_purple_flower_hint.mp3",
      "m": "themes/heart_words/audio/m/p2_purple_flower_hint.mp3"
     }
    },
    {
     "key": "blue_marble",
     "name": "작은 파란 구슬",
     "x": 49,
     "y": 94,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "아래쪽 풀밭, 반짝이는 작은 파란 점을 찾아보세요. 하나뿐이에요.",
     "line": "작은 파란 구슬이에요. 풀 사이에서 빛나요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p2_blue_marble.mp3",
      "m": "themes/heart_words/audio/m/p2_blue_marble.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p2_blue_marble_hint.mp3",
      "m": "themes/heart_words/audio/m/p2_blue_marble_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "🪨",
    "x": 50.5,
    "y": 48,
    "r": 9.0,
    "prompt": "가방 주머니의 돌을 살짝 눌러 보세요.",
    "success": "문장 조각을 모았어요 — ‘내 전부가’",
    "fragment": "내 전부가"
   },
   "animation": {
    "ambient": "나뭇잎 그림자가 느리게 흔들린다",
    "touch": "돌 둘레에 옅은 빛 고리가 한 번 번진다"
   },
   "aspect": [
    1280,
    864
   ],
   "hero": {
    "name": "봄이",
    "cx": 46,
    "cy": 45
   },
   "audio": {
    "f": "themes/heart_words/audio/f/p2.mp3",
    "m": "themes/heart_words/audio/m/p2.mp3"
   },
   "congratsAudio": {
    "f": "themes/heart_words/audio/f/p2_congrats.mp3",
    "m": "themes/heart_words/audio/m/p2_congrats.mp3"
   }
  },
  {
   "id": "heart_words_p3",
   "title": "입술 앞에서 멈춘 말",
   "image": "themes/heart_words/p3.jpg",
   "story": [
    "세월이 흘러 봄이는 어른이 되었어요. 어느 아침, 아이가 우유를 쏟고 고개를 숙였지요.",
    "옛말이 입술 앞까지 올라왔어요. 봄이는 숨을 한 번 쉬고, 아이 눈높이에 앉았어요. “괜찮아. 같이 닦자.” 그 순간, 마음의 돌이 조금 가벼워졌어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 멈추는 용기를 보았네요.",
   "items": [
    {
     "key": "white_teapot",
     "name": "하얀 주전자",
     "x": 7,
     "y": 25,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 조리대 위, 둥글고 하얀 그릇을 찾아보세요.",
     "line": "하얀 주전자예요. 아침 차를 준비해요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p3_white_teapot.mp3",
      "m": "themes/heart_words/audio/m/p3_white_teapot.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p3_white_teapot_hint.mp3",
      "m": "themes/heart_words/audio/m/p3_white_teapot_hint.mp3"
     }
    },
    {
     "key": "round_clock",
     "name": "동그란 시계",
     "x": 88,
     "y": 8,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "오른쪽 위 벽, 점만 찍힌 동그라미를 찾아보세요.",
     "line": "동그란 시계예요. 아침 시간을 알려 줘요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p3_round_clock.mp3",
      "m": "themes/heart_words/audio/m/p3_round_clock.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p3_round_clock_hint.mp3",
      "m": "themes/heart_words/audio/m/p3_round_clock_hint.mp3"
     }
    },
    {
     "key": "green_apple",
     "name": "초록 사과",
     "x": 19,
     "y": 26,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "바구니 속 과일 사이, 초록빛 동그라미를 찾아보세요.",
     "line": "초록 사과예요. 바구니에서 빼꼼 보여요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p3_green_apple.mp3",
      "m": "themes/heart_words/audio/m/p3_green_apple.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p3_green_apple_hint.mp3",
      "m": "themes/heart_words/audio/m/p3_green_apple_hint.mp3"
     }
    },
    {
     "key": "striped_sock",
     "name": "줄무늬 양말",
     "x": 97,
     "y": 82,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 의자 아래, 줄이 그어진 작은 천을 찾아보세요.",
     "line": "줄무늬 양말이에요. 의자 아래 숨어 있어요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p3_striped_sock.mp3",
      "m": "themes/heart_words/audio/m/p3_striped_sock.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p3_striped_sock_hint.mp3",
      "m": "themes/heart_words/audio/m/p3_striped_sock_hint.mp3"
     }
    },
    {
     "key": "gold_key",
     "name": "작은 금색 열쇠",
     "x": 58.5,
     "y": 46,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "창턱 위, 반짝이는 작은 고리를 찾아보세요. 하나뿐이에요.",
     "line": "작은 금색 열쇠예요. 창턱에서 빛나요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p3_gold_key.mp3",
      "m": "themes/heart_words/audio/m/p3_gold_key.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p3_gold_key_hint.mp3",
      "m": "themes/heart_words/audio/m/p3_gold_key_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "🪨",
    "x": 53,
    "y": 45.5,
    "r": 7.0,
    "prompt": "창턱의 돌을 살짝 눌러 보세요.",
    "success": "문장 조각을 모았어요 — ‘아니야’",
    "fragment": "아니야"
   },
   "animation": {
    "ambient": "창으로 들어온 아침 빛이 천천히 번진다",
    "touch": "돌 둘레에 옅은 빛 고리가 한 번 번진다"
   },
   "aspect": [
    1280,
    864
   ],
   "hero": {
    "name": "어른이 된 봄이",
    "cx": 40,
    "cy": 50
   },
   "audio": {
    "f": "themes/heart_words/audio/f/p3.mp3",
    "m": "themes/heart_words/audio/m/p3.mp3"
   },
   "congratsAudio": {
    "f": "themes/heart_words/audio/f/p3_congrats.mp3",
    "m": "themes/heart_words/audio/m/p3_congrats.mp3"
   }
  },
  {
   "id": "heart_words_p4",
   "title": "돌 위에 그린 해",
   "image": "themes/heart_words/p4.jpg",
   "story": [
    "봄이는 돌을 버리지 않았어요. 그 위에 작은 해를 그려, 아이와 함께 심은 새싹 곁에 놓았지요.",
    "아픈 말은 사라지지 않아도, 그 위에 새 말을 덧그릴 수 있었어요. 봄이는 아이 손을 잡고 조용히 웃었어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 새 말을 덧그렸네요.",
   "items": [
    {
     "key": "blue_watering_can",
     "name": "파란 물뿌리개",
     "x": 11,
     "y": 70,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "왼쪽 앞쪽, 긴 주둥이가 달린 파란 그릇을 찾아보세요.",
     "line": "파란 물뿌리개예요. 새싹에게 물을 줘요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p4_blue_watering_can.mp3",
      "m": "themes/heart_words/audio/m/p4_blue_watering_can.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p4_blue_watering_can_hint.mp3",
      "m": "themes/heart_words/audio/m/p4_blue_watering_can_hint.mp3"
     }
    },
    {
     "key": "sunflower",
     "name": "해바라기",
     "x": 94,
     "y": 20,
     "r": 6.0,
     "difficulty": "easy",
     "hint": "오른쪽 위, 노란 꽃잎이 둥글게 핀 큰 얼굴을 찾아보세요.",
     "line": "해바라기예요. 아침 해를 닮았어요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p4_sunflower.mp3",
      "m": "themes/heart_words/audio/m/p4_sunflower.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p4_sunflower_hint.mp3",
      "m": "themes/heart_words/audio/m/p4_sunflower_hint.mp3"
     }
    },
    {
     "key": "orange_butterfly",
     "name": "주황 나비",
     "x": 7,
     "y": 15,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "왼쪽 잎사귀 사이, 날개를 편 주황 친구를 찾아보세요.",
     "line": "주황 나비예요. 잎 사이에서 쉬고 있어요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p4_orange_butterfly.mp3",
      "m": "themes/heart_words/audio/m/p4_orange_butterfly.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p4_orange_butterfly_hint.mp3",
      "m": "themes/heart_words/audio/m/p4_orange_butterfly_hint.mp3"
     }
    },
    {
     "key": "snail",
     "name": "달팽이",
     "x": 83,
     "y": 81,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 큰 잎 위, 소용돌이 집을 진 친구를 찾아보세요.",
     "line": "달팽이예요. 큰 잎 위를 천천히 가요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p4_snail.mp3",
      "m": "themes/heart_words/audio/m/p4_snail.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p4_snail_hint.mp3",
      "m": "themes/heart_words/audio/m/p4_snail_hint.mp3"
     }
    },
    {
     "key": "pink_heart_pebble",
     "name": "작은 분홍 하트 모양",
     "x": 37.5,
     "y": 94,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "아래쪽 길 위, 분홍빛 작은 하트를 찾아보세요. 하나뿐이에요.",
     "line": "작은 분홍 하트 모양이에요. 길 위에 콕 놓여 있어요.",
     "audio": {
      "f": "themes/heart_words/audio/f/p4_pink_heart_pebble.mp3",
      "m": "themes/heart_words/audio/m/p4_pink_heart_pebble.mp3"
     },
     "hintAudio": {
      "f": "themes/heart_words/audio/f/p4_pink_heart_pebble_hint.mp3",
      "m": "themes/heart_words/audio/m/p4_pink_heart_pebble_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "touch",
    "stamp": "☀️",
    "x": 58,
    "y": 82,
    "r": 9.0,
    "prompt": "해가 그려진 돌을 살짝 눌러 보세요.",
    "success": "문장 조각을 모았어요 — ‘나는 다시 쓸 수 있어’",
    "fragment": "나는 다시 쓸 수 있어"
   },
   "animation": {
    "ambient": "새싹 잎이 아주 느리게 흔들린다",
    "touch": "돌 위 해 둘레로 따뜻한 빛이 한 번 번진다"
   },
   "aspect": [
    1280,
    864
   ],
   "hero": {
    "name": "봄이와 아이",
    "cx": 50,
    "cy": 55
   },
   "audio": {
    "f": "themes/heart_words/audio/f/p4.mp3",
    "m": "themes/heart_words/audio/m/p4.mp3"
   },
   "congratsAudio": {
    "f": "themes/heart_words/audio/f/p4_congrats.mp3",
    "m": "themes/heart_words/audio/m/p4_congrats.mp3"
   }
  }
 ],
 "version": "1.0",
 "soul": {
  "theme": "부모 탓으로 단정하지 않는다. 아픈 말은 내 전부가 아니며, 어른이 되어 스스로 고쳐 쓸 수 있다.",
  "reading": {
   "child": "아픈 말을 들은 날에도 나는 소중하다는 위로",
   "adult": "마음에 남은 말을 자기 아이에게 물려주지 않고 고쳐 쓰는 용기"
  },
  "fragments": [
   {
    "page": 1,
    "fragment": "그 말은"
   },
   {
    "page": 2,
    "fragment": "내 전부가"
   },
   {
    "page": 3,
    "fragment": "아니야"
   },
   {
    "page": 4,
    "fragment": "나는 다시 쓸 수 있어"
   }
  ],
  "fullSentence": "그 말은 내 전부가 아니야. 나는 다시 쓸 수 있어."
 },
 "audioNote": "BGM: AI 음악도구(music CLI)로 새로 생성한 연주곡(보컬 없음, 60.000초, 모노 44.1kHz 96kbps, -19.5 LUFS, LRA 12.4 LU, TP -1.40 dBFS, 도입 무음 0, 끝 2초 페이드 아웃). 성우: f SunHiNeural · m InJoonNeural(-4%). 엔딩 성우 음원은 이름 자리가 비어 있는 endingFallback 대본을 읽는다.",
 "introAudio": {
  "f": "themes/heart_words/audio/f/intro.mp3",
  "m": "themes/heart_words/audio/m/intro.mp3"
 },
 "endingAudio": {
  "f": "themes/heart_words/audio/f/ending.mp3",
  "m": "themes/heart_words/audio/m/ending.mp3"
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
        pos = shelves.index(AFTER_SHELF) + 1 if AFTER_SHELF in shelves else len(shelves)
        shelves.insert(pos, SHELF)
        print("shelves 에 %r 추가 (위치 %d)" % (SHELF, shelves.index(SHELF)))
    # 뮤즈 작품 두 편의 shelf 만 옮긴다(preview·다른 필드는 그대로).
    for t in themes:
        if t.get("id") in MOVE_IDS and t.get("shelf") != SHELF:
            print("shelf 이동: %s %r → %r" % (t["id"], t.get("shelf"), SHELF))
            t["shelf"] = SHELF
    # 빈 책장 정리 — "🌙 창작 동화" 에 남는 작품이 없으면 shelves 에서 뺀다.
    if AFTER_SHELF in shelves and not any(t.get("shelf") == AFTER_SHELF for t in themes):
        shelves.remove(AFTER_SHELF)
        print("빈 책장 %r 를 shelves 에서 제거" % AFTER_SHELF)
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
