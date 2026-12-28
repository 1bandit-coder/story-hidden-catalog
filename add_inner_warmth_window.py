#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《창가에서 온 작은 온도》 v1.0 (미공개 preview:true) 내면화 동화 테마를 catalog.json 에 넣는다.

  python3 add_inner_warmth_window.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_inner_warmth_window.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· 4쪽 · 소품 20개 (쪽마다 쉬움 2 + 빼꼼 숨김 2 + 고난도 1)
· "preview": true (스찾 관리자 검수 전까지 비공개)
· shelf: "🌙 창작 동화" (catalog shelves 에 문자열로 — 객체 금지)
· 그림 : themes/inner_warmth_window/cover.jpg (960×1200) · p1~p4.jpg (1280×853) 수채화 동화
· BGM  : bgm/bgm_inner_warmth_window.mp3 (music CLI AI 연주곡 — 펠트 피아노·스트링 패드·어쿠스틱 기타,
         60.000초 · 모노 44.1kHz 96kbps · 도입 무음 0 · 끝 2초 페이드 아웃 · -19.5 LUFS · LRA ≥ 7.0 LU · TP ≤ -1.0 dBFS)
· 성우 : make_audio.py --theme inner_warmth_window --write-catalog (f SunHiNeural / m InJoonNeural, rate -4%)
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SHELF = "🌙 창작 동화"
TID = "inner_warmth_window"

THEME = json.loads(r"""
{
 "id": "inner_warmth_window",
 "title": "창가에서 온 작은 온도",
 "subtitle": "웅크렸던 어린 날의 나에게 건네는 작은 온기",
 "shelf": "🌙 창작 동화",
 "preview": true,
 "accent": "#c08a4f",
 "cover": "themes/inner_warmth_window/cover.jpg",
 "coverFocus": [
  50,
  55
 ],
 "bgm": "bgm/bgm_inner_warmth_window.mp3",
 "intro": [
  "비가 그친 오후, 조용한 방 창가에 작은 빛 한 조각이 내려앉았어요. 늘 발소리를 살피던 아이가 그 빛을 발견했지요.",
  "아이는 그 따뜻함을 따라, 아주 오래된 기억 속으로 천천히 걸어갔어요."
 ],
 "ending": "달빛과 노란 스탠드가 함께 방을 데운 밤, 아이는 따뜻한 차 한 잔을 두 손으로 감쌌어요. 그리고 아주 오래전, 발소리를 살피며 웅크렸던 작은 자신에게 조용히 말을 걸었답니다. “그때의 너는 아무것도 잘못하지 않았어. 그저 안전하고 싶었을 뿐이야.” 오늘의 자신에게는 이렇게 속삭였지요. “지금까지 잘 버텨 왔어, 네 탓이 아니야.” 창가에서 온 작은 온도는 그 말을 밤하늘 끝까지 조용히 데려다주었어요.",
 "game": {
  "name": "작은 온기 조각 모으기 — 문장 조각 모으기",
  "stamps": 4,
  "rule": "쪽마다 게임 지점 1개. p1 드래그, p2·p3·p4 터치. 온기 조각은 점수가 아니라 문장 조각이다. p1 '지금까지', p2 '잘', p3 '버텨 왔어'를 모으고 p4에서 마지막 조각을 열면 전체 문장 '지금까지 잘 버텨 왔어. 네 탓이 아니야.'가 한 줄씩 떠오른다. 아무것도 누르지 않고 넘겨도 스토리는 변하지 않는다. 터치 지점은 TV에서도 보이게 크게(r 13~14%) 잡았다.",
  "reward": "지금까지 잘 버텨 왔어. 네 탓이 아니야.",
  "fragments": [
   "지금까지",
   "잘",
   "버텨 왔어",
   "지금까지 잘 버텨 왔어. 네 탓이 아니야."
  ]
 },
 "pages": [
  {
   "id": "inner_warmth_window_p1",
   "title": "비 온 뒤, 조용한 창가",
   "image": "themes/inner_warmth_window/p1.jpg",
   "story": [
    "비가 그친 뒤, 방은 씻은 듯 조용했어요. 작은 아이는 늘 그랬듯 발소리를 살피며, 커튼 사이로 새어 든 빛 한 조각을 발견했지요.",
    "‘저 빛은 왜 이렇게 따뜻하지?’ 아이는 처음으로, 숨을 길게 한 번 내쉬어 보았어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 창가로 가까이 걸어가 볼까요?",
   "items": [
    {
     "key": "curtain",
     "name": "노란 커튼",
     "x": 51.0,
     "y": 33.5,
     "r": 8.5,
     "hint": "빛을 반쯤 가리고 창가에 부드럽게 드리워진, 꿀빛 너울을 찾아보세요.",
     "line": "노란 커튼 사이로 햇살 한 조각이 미끄러져 들어와요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p1_curtain.mp3",
      "m": "themes/inner_warmth_window/audio/m/p1_curtain.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p1_curtain_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p1_curtain_hint.mp3"
     }
    },
    {
     "key": "window",
     "name": "빗방울 창문",
     "x": 70.3,
     "y": 35.2,
     "r": 10.5,
     "hint": "방 안 가운데, 어제 내린 비를 아직 머금은 네모난 유리를 찾아보세요.",
     "line": "빗방울이 앉은 창문 너머로 세상이 반짝여요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p1_window.mp3",
      "m": "themes/inner_warmth_window/audio/m/p1_window.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p1_window_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p1_window_hint.mp3"
     }
    },
    {
     "key": "squirrel",
     "name": "커튼 뒤 다람쥐",
     "x": 53.8,
     "y": 53.4,
     "r": 4.0,
     "hint": "꿀빛 너울 끝자락에서 동그란 귀 두 개만 빼꼼 내민 갈색 친구를 찾아보세요.",
     "line": "커튼 뒤에 숨은 다람쥐가 조심스레 인사를 해요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p1_squirrel.mp3",
      "m": "themes/inner_warmth_window/audio/m/p1_squirrel.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p1_squirrel_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p1_squirrel_hint.mp3"
     }
    },
    {
     "key": "frog",
     "name": "화분 속 개구리",
     "x": 84.2,
     "y": 49.2,
     "r": 3.8,
     "hint": "초록 잎 사이로 동그란 눈 두 개만 내민 이를 찾아보세요.",
     "line": "화분 잎 사이에서 개구리가 빼꼼 얼굴을 내밀었어요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p1_frog.mp3",
      "m": "themes/inner_warmth_window/audio/m/p1_frog.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p1_frog_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p1_frog_hint.mp3"
     }
    },
    {
     "key": "letter",
     "name": "책 틈 편지",
     "x": 31.2,
     "y": 61.1,
     "r": 3.8,
     "hint": "선반에 꽂힌 두 권 사이에 반쯤 기대어 선 하얀 네모를 찾아보세요.",
     "line": "책 틈에 끼워 둔 편지가 살짝 고개를 내밀었어요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p1_letter.mp3",
      "m": "themes/inner_warmth_window/audio/m/p1_letter.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p1_letter_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p1_letter_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "drag",
    "stamp": "🕯️",
    "x": 70.3,
    "y": 35.2,
    "r": 13.0,
    "fromX": 31.2,
    "fromY": 61.1,
    "prompt": "책 틈에서 찾은 편지를 빗방울 창문 쪽으로 끌어다 놓아 보세요.",
    "success": "첫 번째 문장 조각을 모았어요 — ‘지금까지’",
    "fragment": "지금까지"
   },
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "작은 아이",
    "cx": 8.0,
    "cy": 62.0
   },
   "audio": {
    "f": "themes/inner_warmth_window/audio/f/p1.mp3",
    "m": "themes/inner_warmth_window/audio/m/p1.mp3"
   },
   "congratsAudio": {
    "f": "themes/inner_warmth_window/audio/f/p1_congrats.mp3",
    "m": "themes/inner_warmth_window/audio/m/p1_congrats.mp3"
   }
  },
  {
   "id": "inner_warmth_window_p2",
   "title": "복도 끝, 다락 계단",
   "image": "themes/inner_warmth_window/p2.jpg",
   "story": [
    "빛을 따라 나온 곳은, 낡은 복도 끝 다락 계단이었어요. 아이는 마음을 닫아걸었던 오래된 문 앞에 조용히 서 보았지요.",
    "그런데 계단 위에는 작은 온기 조각들이 반짝이며 흩어져 있었어요. 아이는 한 칸씩, 천천히 발을 올려놓았어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 다락 계단을 올라가 볼까요?",
   "items": [
    {
     "key": "stairs",
     "name": "다락 계단",
     "x": 73.7,
     "y": 68.8,
     "r": 10.0,
     "hint": "벽지가 바랜 복도 끝, 위층으로 이어지는 나무 발자국을 찾아보세요.",
     "line": "다락 계단을 한 칸, 또 한 칸 올라가 볼까요?",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p2_stairs.mp3",
      "m": "themes/inner_warmth_window/audio/m/p2_stairs.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p2_stairs_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p2_stairs_hint.mp3"
     }
    },
    {
     "key": "lantern",
     "name": "다락 등불",
     "x": 59.4,
     "y": 21.2,
     "r": 5.0,
     "hint": "어둑한 위층 문 옆에서 주황빛을 새어 내는 작은 유리를 찾아보세요.",
     "line": "다락 등불이 발밑을 따뜻하게 비춰 줘요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p2_lantern.mp3",
      "m": "themes/inner_warmth_window/audio/m/p2_lantern.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p2_lantern_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p2_lantern_hint.mp3"
     }
    },
    {
     "key": "cat",
     "name": "문틈 고양이",
     "x": 29.0,
     "y": 67.2,
     "r": 5.0,
     "hint": "살짝 열린 오래된 나무 판 사이로 얼굴을 내민 주황빛 친구를 찾아보세요.",
     "line": "문틈 고양이가 오늘도 네가 오길 기다렸대요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p2_cat.mp3",
      "m": "themes/inner_warmth_window/audio/m/p2_cat.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p2_cat_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p2_cat_hint.mp3"
     }
    },
    {
     "key": "mouse",
     "name": "계단 밑 생쥐",
     "x": 51.8,
     "y": 82.8,
     "r": 4.2,
     "hint": "나무 기둥 발치에서 동그란 귀만 빼꼼 내민 작은 회색 친구를 찾아보세요.",
     "line": "계단 밑 생쥐가 작은 코를 씰룩이며 인사해요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p2_mouse.mp3",
      "m": "themes/inner_warmth_window/audio/m/p2_mouse.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p2_mouse_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p2_mouse_hint.mp3"
     }
    },
    {
     "key": "bell",
     "name": "난간 끝 방울",
     "x": 56.8,
     "y": 54.6,
     "r": 4.2,
     "hint": "손잡이 기둥 꼭대기에 올라앉은 노란빛 쇠조각을 찾아보세요.",
     "line": "난간 끝 방울이 딸랑, 용기를 내라고 말해요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p2_bell.mp3",
      "m": "themes/inner_warmth_window/audio/m/p2_bell.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p2_bell_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p2_bell_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "tap",
    "stamp": "🔥",
    "x": 59.4,
    "y": 21.2,
    "r": 14.0,
    "prompt": "다락 등불을 눌러 불빛을 모아 보세요.",
    "success": "두 번째 문장 조각을 모았어요 — ‘잘’",
    "fragment": "잘"
   },
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "작은 아이",
    "cx": 67.2,
    "cy": 61.0
   },
   "audio": {
    "f": "themes/inner_warmth_window/audio/f/p2.mp3",
    "m": "themes/inner_warmth_window/audio/m/p2.mp3"
   },
   "congratsAudio": {
    "f": "themes/inner_warmth_window/audio/f/p2_congrats.mp3",
    "m": "themes/inner_warmth_window/audio/m/p2_congrats.mp3"
   }
  },
  {
   "id": "inner_warmth_window_p3",
   "title": "초저녁 골목, 기다려 준 불빛",
   "image": "themes/inner_warmth_window/p3.jpg",
   "story": [
    "계단을 내려오니 해가 부드럽게 기울고, 초저녁 골목에는 가로등이 먼저 켜져 있었어요. 아이는 벤치 끝에 조금 떨어져 앉았지요.",
    "그런데 멀찍이 거리를 두고 보던 세상이, 사실은 조용히 곁을 기다려 주고 있었어요. 가게 불빛도, 골목의 작은 친구들도 모두요."
   ],
   "congrats": "다섯 가지를 다 찾았어요! 이제 골목의 불빛을 바라볼까요?",
   "items": [
    {
     "key": "streetlamp",
     "name": "골목 가로등",
     "x": 27.5,
     "y": 19.3,
     "r": 8.0,
     "hint": "해 질 녘 길가에 키 크게 서서 은은한 빛을 내리는 기둥을 찾아보세요.",
     "line": "골목 가로등이 먼저 켜져 길을 기다리고 있었어요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p3_streetlamp.mp3",
      "m": "themes/inner_warmth_window/audio/m/p3_streetlamp.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p3_streetlamp_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p3_streetlamp_hint.mp3"
     }
    },
    {
     "key": "bench",
     "name": "나무 벤치",
     "x": 46.1,
     "y": 63.9,
     "r": 8.0,
     "hint": "가게 앞, 아이가 앉아 있는 길쭉한 걸상의 등받이를 찾아보세요.",
     "line": "나무 벤치가 조용히 옆자리를 내어 주었어요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p3_bench.mp3",
      "m": "themes/inner_warmth_window/audio/m/p3_bench.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p3_bench_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p3_bench_hint.mp3"
     }
    },
    {
     "key": "cat",
     "name": "벤치 아래 고양이",
     "x": 42.8,
     "y": 83.4,
     "r": 4.2,
     "hint": "발밑 그늘에서 동그란 얼굴만 빼꼼 내민 주황 친구를 찾아보세요.",
     "line": "벤치 아래 고양이가 빼꼼 얼굴을 내밀었어요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p3_cat.mp3",
      "m": "themes/inner_warmth_window/audio/m/p3_cat.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p3_cat_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p3_cat_hint.mp3"
     }
    },
    {
     "key": "sparrow",
     "name": "처마 위 참새",
     "x": 51.5,
     "y": 15.5,
     "r": 4.2,
     "hint": "붉은 기와 끝자락 위에 몸만 내민 갈색의 작은 날짐승을 찾아보세요.",
     "line": "처마 위 참새가 고개만 살짝 내밀고 지켜보고 있어요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p3_sparrow.mp3",
      "m": "themes/inner_warmth_window/audio/m/p3_sparrow.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p3_sparrow_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p3_sparrow_hint.mp3"
     }
    },
    {
     "key": "star_mobile",
     "name": "가게 창 별등",
     "x": 47.3,
     "y": 43.7,
     "r": 4.0,
     "hint": "불 켜진 진열 너머로 사슬에 매달려 반짝이는 노란 모빌을 찾아보세요.",
     "line": "가게 창 별등이 살랑살랑 반짝이며 반겨요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p3_star_mobile.mp3",
      "m": "themes/inner_warmth_window/audio/m/p3_star_mobile.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p3_star_mobile_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p3_star_mobile_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "tap",
    "stamp": "⭐",
    "x": 47.3,
    "y": 43.7,
    "r": 14.0,
    "prompt": "가게 창 별등을 눌러 반짝임을 모아 보세요.",
    "success": "세 번째 문장 조각을 모았어요 — ‘버텨 왔어’",
    "fragment": "버텨 왔어"
   },
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "작은 아이",
    "cx": 56.9,
    "cy": 63.9
   },
   "audio": {
    "f": "themes/inner_warmth_window/audio/f/p3.mp3",
    "m": "themes/inner_warmth_window/audio/m/p3.mp3"
   },
   "congratsAudio": {
    "f": "themes/inner_warmth_window/audio/f/p3_congrats.mp3",
    "m": "themes/inner_warmth_window/audio/m/p3_congrats.mp3"
   }
  },
  {
   "id": "inner_warmth_window_p4",
   "title": "달빛과 스탠드, 그리고 한 잔의 차",
   "image": "themes/inner_warmth_window/p4.jpg",
   "story": [
    "집으로 돌아온 밤, 달빛과 노란 스탠드가 함께 방을 데우고 있었어요. 아이는 따뜻한 차 한 잔을 두 손으로 감싸며, 아주 오래전 웅크렸던 자신을 떠올렸지요.",
    "‘그때의 나는, 그저 안전하고 싶었을 뿐이었어.’ 아이는 지금의 자신을 꼭 안아 주며 조용히 말했어요. “지금 이대로도 괜찮아.”"
   ],
   "congrats": "다섯 가지를 다 찾았어요! 이제 따뜻한 차 한 잔을 들어 볼까요?",
   "items": [
    {
     "key": "lamp",
     "name": "노란 스탠드",
     "x": 20.0,
     "y": 39.6,
     "r": 8.5,
     "hint": "탁자 위에서 방 안 가득 꿀빛을 채우는 커다란 모자를 찾아보세요.",
     "line": "노란 스탠드가 방 안 가득 포근한 빛을 채워요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p4_lamp.mp3",
      "m": "themes/inner_warmth_window/audio/m/p4_lamp.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p4_lamp_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p4_lamp_hint.mp3"
     }
    },
    {
     "key": "teacup",
     "name": "따뜻한 찻잔",
     "x": 60.7,
     "y": 57.6,
     "r": 4.5,
     "hint": "아이 두 손에 안겨 김이 모락모락 오르는 작은 그릇을 찾아보세요.",
     "line": "따뜻한 찻잔이 두 손을 녹여 줘요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p4_teacup.mp3",
      "m": "themes/inner_warmth_window/audio/m/p4_teacup.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p4_teacup_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p4_teacup_hint.mp3"
     }
    },
    {
     "key": "squirrel",
     "name": "쿠션 뒤 다람쥐",
     "x": 46.2,
     "y": 60.0,
     "r": 4.5,
     "hint": "푹신한 등받이 옆에서 동그란 귀와 복슬한 꼬리만 빼꼼 내민 갈색 친구를 찾아보세요.",
     "line": "쿠션 뒤 다람쥐가 꼬리를 살랑이며 웃고 있어요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p4_squirrel.mp3",
      "m": "themes/inner_warmth_window/audio/m/p4_squirrel.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p4_squirrel_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p4_squirrel_hint.mp3"
     }
    },
    {
     "key": "frog",
     "name": "주전자 옆 개구리",
     "x": 25.8,
     "y": 58.9,
     "r": 4.0,
     "hint": "차 우려내는 그릇 옆으로 동그란 눈만 내민 초록 친구를 찾아보세요.",
     "line": "주전자 옆 개구리가 빼꼼 얼굴을 내밀었어요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p4_frog.mp3",
      "m": "themes/inner_warmth_window/audio/m/p4_frog.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p4_frog_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p4_frog_hint.mp3"
     }
    },
    {
     "key": "star",
     "name": "창밖 작은 별",
     "x": 81.7,
     "y": 18.3,
     "r": 3.5,
     "hint": "둥근 유리 너머 깊은 밤하늘에 외롭게 반짝이는 한 점 빛을 찾아보세요.",
     "line": "창밖 작은 별이 오늘도 수고했대요.",
     "audio": {
      "f": "themes/inner_warmth_window/audio/f/p4_star.mp3",
      "m": "themes/inner_warmth_window/audio/m/p4_star.mp3"
     },
     "hintAudio": {
      "f": "themes/inner_warmth_window/audio/f/p4_star_hint.mp3",
      "m": "themes/inner_warmth_window/audio/m/p4_star_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "tap",
    "stamp": "🍵",
    "x": 60.7,
    "y": 57.6,
    "r": 13.0,
    "prompt": "아이가 든 찻잔을 눌러 마지막 온기를 열어 보세요. 문장 조각을 다 모았다면, 이름을 넣고 마지막 문장이 열려요.",
    "success": "마지막 조각이 열렸어요 — ‘지금까지 잘 버텨 왔어. 네 탓이 아니야.’",
    "fragment": "지금까지 잘 버텨 왔어. 네 탓이 아니야.",
    "nameInput": {
     "essential": true,
     "spec": "soul.nameInput 참조",
     "timing": "마지막 문장 열기 직전"
    }
   },
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "작은 아이",
    "cx": 57.0,
    "cy": 56.3
   },
   "audio": {
    "f": "themes/inner_warmth_window/audio/f/p4.mp3",
    "m": "themes/inner_warmth_window/audio/m/p4.mp3"
   },
   "congratsAudio": {
    "f": "themes/inner_warmth_window/audio/f/p4_congrats.mp3",
    "m": "themes/inner_warmth_window/audio/m/p4_congrats.mp3"
   }
  }
 ],
 "version": "1.0",
 "soul": {
  "theme": "어린 날 웅크렸던 것은 나약함이 아니라, 그때 우리가 할 수 있었던 가장 다정한 방법이었다.",
  "twist": "늘 발소리를 살피며 커튼 뒤에 숨던 아이가, 시간을 지나 오늘의 자신에게 따뜻한 차 한 잔을 건넨다.",
  "reading": {
   "child": "따뜻한 안심 — ‘지금 이대로도 괜찮아’라는 포옹",
   "adult": "누구도 탓하지 않고, 그때 그렇게 웅크릴 수밖에 없었던 어린 나를 오늘의 내가 조용히 안아 주는 문장"
  },
  "fragments": [
   {
    "page": 1,
    "fragment": "지금까지",
    "meaning": "발소리를 살피며 조용히 걸어온 긴 시간"
   },
   {
    "page": 2,
    "fragment": "잘",
    "meaning": "다락 계단을 한 칸씩 올라가며 모은 작은 용기"
   },
   {
    "page": 3,
    "fragment": "버텨 왔어",
    "meaning": "기다려 준 불빛 아래에서 알아봐 주는 말"
   },
   {
    "page": 4,
    "fragment": "지금까지 잘 버텨 왔어. 네 탓이 아니야.",
    "meaning": "오늘의 내가 어린 나에게 건네는 안아 주는 문장"
   }
  ],
  "fullSentence": "지금까지 잘 버텨 왔어. 네 탓이 아니야.",
  "blankLetter": {
   "inEnding": true,
   "template": "지금까지 잘 버텨 왔어, ___. 네 탓이 아니야.",
   "howToRead": "이름 입력을 건너뛴 독자를 위한 빈칸 문장. 마음속으로 자기 이름을 넣어 읽는다.",
   "requiresAppChange": false,
   "role": "건너뛰기 폴백"
  },
  "nameInput": {
   "essential": true,
   "timing": "마지막 쪽(p4)에서 마지막 문장을 열기 직전. 저장된 이름이 있으면 입력 화면을 건너뛰고 바로 문장을 연다.",
   "label": "내 이름",
   "placeholder": "예: 지민, 소미, 민준",
   "helpText": "지금의 자기 이름을 넣어 보세요. 한 번 넣으면 이 기기가 기억해요.",
   "confirmLabel": "이 이름으로 문장 열기",
   "skipLabel": "건너뛰기",
   "maxLength": 20,
   "trim": true,
   "storageKey": "inner_warmth_window_name",
   "storage": "기기 로컬 저장소에만 저장. 서버 업로드·전송 없음.",
   "template": "지금까지 잘 버텨 왔어, {name}{이가}. 네 탓이 아니야.",
   "fallbackTemplate": "지금까지 잘 버텨 왔어, ___. 네 탓이 아니야.",
   "allowSkip": true,
   "skipBehavior": "빈칸 문장으로 진행한다. 건너뛴 사실은 저장하지 않으므로 다음 완성 때 다시 한 번만 물어본다. 빠르게 넘기는 독자를 막지 않는다.",
   "rememberRule": "한 번 입력하면 저장해 다음 방문·재실행 때 자동 채움하고 다시 묻지 않는다.",
   "changeAndDelete": "문장 카드에 '이름 바꾸기'와 '이름 지우기'를 둔다. 바꾸면 저장값을 교체하고, 지우면 저장값을 삭제해 다음 완성 때 다시 입력받는다.",
   "emptyInput": "공백만 입력하면 건너뛰기와 같게 처리한다.",
   "notice": "마지막 문장을 열기 전에 내 이름을 한 번 넣어 보세요. 한 번 넣은 이름은 기기가 기억해서 다음에는 다시 묻지 않아요. 넣지 않고 건너뛰면 빈칸으로 그대로 읽을 수 있어요.",
   "particleRule": "이름 마지막 글자의 받침 유무로 {이가}를 자동 선택한다. 받침이 있으면 \"이가\", 없으면 \"가\"를 붙인다. 한글 음절이 아닌 글자로 끝나면 \"가\"를 기본값으로 쓴다.",
   "particleExamples": [
    "지민 → 지민이가",
    "소미 → 소미가",
    "민준 → 민준이가",
    "지수 → 지수가",
    "(빈 이름/건너뛰기) → ___가"
   ],
   "alternativeTemplate": "지금까지 잘 버텨 왔어, {name}{이가}. 참 잘했어. 네 탓이 아니야.",
   "alternativeNote": "문장을 조금 더 길게 읽고 싶을 때 선택할 수 있는 대안 템플릿. 조사 자동 처리는 같다."
  }
 },
 "endingNotice": "마지막 문장을 열기 전에 내 이름을 한 번 넣어 보세요. 한 번 넣은 이름은 기기가 기억해서 다음에는 다시 묻지 않아요. 넣지 않고 건너뛰면 빈칸으로 그대로 읽을 수 있어요.",
 "introAudio": {
  "f": "themes/inner_warmth_window/audio/f/intro.mp3",
  "m": "themes/inner_warmth_window/audio/m/intro.mp3"
 },
 "endingAudio": {
  "f": "themes/inner_warmth_window/audio/f/ending.mp3",
  "m": "themes/inner_warmth_window/audio/m/ending.mp3"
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
