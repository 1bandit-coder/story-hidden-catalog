#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《달빛 우체국》 v7 (미공개 preview:true) 테마를 catalog.json 에 넣는다.

  python3 add_moonlight_postoffice.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_moonlight_postoffice.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· 뮤즈 작품(work/moonlight_postoffice_v7) 편입 — 4쪽 · 소품 16개
· "preview": true (스찾 관리자 검수 전까지 비공개)
· shelf: "🌙 창작 동화" (catalog shelves 에 문자열로 추가 — 객체 금지)
· 그림 : themes/moonlight_postoffice/cover.jpg · p1.jpg ~ p4.jpg (1280×853)
· BGM  : bgm/bgm_moonlight_postoffice.mp3 (music CLI AI 연주곡 — 펠트 피아노·하프·오르골·스트링 패드,
         60.000초 · 모노 44.1kHz 96kbps · 도입 무음 제거 · 끝 2초 페이드 아웃 · -19.5 LUFS · TP -1.19 dBFS · LRA 10.9 LU)
· v7 보정: p4 bed 핀 (58.0, 50.0) → (73.0, 60.0) 파란 이불 중앙,
           soul.nameInput.placeholder 이전 예시를 가명으로 교체,
           p4 teacup 힌트의 "김이 모락모락 나는" → "파란 꽃무늬가 그려진"
· 성우 음원 84개(남 InJoonNeural / 여 SunHiNeural) 경로는 THEME 에 포함 — 새로 만들려면 `python3 make_audio.py --theme moonlight_postoffice --write-catalog`
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SHELF = "🌙 창작 동화"
TID = "moonlight_postoffice"

THEME = json.loads(r"""
{
 "id": "moonlight_postoffice",
 "title": "달빛 우체국",
 "subtitle": "어제의 내가 오늘의 나에게 보낸 위로",
 "shelf": "🌙 창작 동화",
 "preview": true,
 "accent": "#2b3a67",
 "cover": "themes/moonlight_postoffice/cover.jpg",
 "coverFocus": [
  50,
  55
 ],
 "bgm": "bgm/bgm_moonlight_postoffice.mp3",
 "intro": [
  "달이 뜬 밤, 작은 우체국 문 앞에 하얀 소식이 놓여 있었어요. 받는 사람 이름은 달빛에 가려 흐릿했지요.",
  "토끼 우체부는 남의 소식을 전하는 줄 알고, 달빛 아래 길을 나섰어요."
 ],
 "ending": "집에 닿아 다시 보니, 흐릿하던 이름이 또렷해졌어요. 토끼 자기 이름이었지요. 어제의 토끼가, 오늘 하루를 버텨 낼 오늘의 토끼에게 미리 보낸 위로였어요. 편지에는 이렇게 적혀 있었답니다. “오늘도 많이 애썼어. 내일의 내가.” 토끼는 한참 웃다가, 내일의 자기를 위해 새 편지를 쓰기 시작했어요. 달빛은 그 편지를 조용히 비추고 있었어요.",
 "game": {
  "name": "달빛 우표 모으기 — 문장 조각 모으기",
  "stamps": 4,
  "rule": "쪽마다 게임 지점 1개. p1 드래그, p2·p3·p4 터치. 우표는 점수가 아니라 편지 문장 조각이다. p1 '오늘도', p2 '많이', p3 '애썼어'를 모으고 p4에서 편지를 열면 전체 문장 '오늘도 많이 애썼어. 내일의 내가.'가 한 줄씩 떠오른다. 아무것도 누르지 않고 넘겨도 스토리는 변하지 않는다. 터치 지점은 TV에서도 보이게 크게(r 13~14%) 잡았다.",
  "reward": "오늘도 많이 애썼어. 내일의 내가.",
  "fragments": [
   "오늘도",
   "많이",
   "애썼어",
   "오늘도 많이 애썼어. 내일의 내가."
  ]
 },
 "pages": [
  {
   "id": "moonlight_postoffice_p1",
   "title": "달빛 아래 도착한 소식",
   "image": "themes/moonlight_postoffice/p1.jpg",
   "story": [
    "밤 근무를 마친 토끼 우체부는 어깨가 축 처져 있었어요. 그런데 문 앞에 하얀 소식이 놓여 있었지요. 받는 사람 이름은 달빛에 가려 보이지 않았어요.",
    "‘누군가 기다리는 소식이겠지.’ 토끼는 남의 하루를 전하러, 지친 발걸음으로 다시 길을 나섰어요."
   ],
   "congrats": "네 가지를 다 찾았어요! 이제 길을 떠나 볼까요?",
   "items": [
    {
     "key": "mailbox",
     "name": "빨간 우체통",
     "x": 17.2,
     "y": 77.2,
     "r": 7.0,
     "hint": "꽃밭 옆, 길가에 우뚝 선 빨간 통을 찾아보세요.",
     "line": "빨간 우체통! 소식을 넣는 곳이에요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p1_mailbox.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p1_mailbox.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p1_mailbox_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p1_mailbox_hint.mp3"
     }
    },
    {
     "key": "cat",
     "name": "주황 고양이",
     "x": 89.1,
     "y": 81.9,
     "r": 6.0,
     "hint": "집 오른쪽, 꽃들 사이에 앉아 이쪽을 보는 친구를 찾아보세요.",
     "line": "주황 고양이가 배웅을 나왔네요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p1_cat.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p1_cat.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p1_cat_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p1_cat_hint.mp3"
     }
    },
    {
     "key": "letter",
     "name": "하얀 봉투",
     "x": 66.8,
     "y": 78.0,
     "r": 5.5,
     "hint": "문 앞 나무 단 위에 놓인 하얀 네모를 찾아보세요.",
     "line": "하얀 봉투예요. 받는 사람 이름은 달빛에 가려 흐릿해요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p1_letter.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p1_letter.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p1_letter_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p1_letter_hint.mp3"
     }
    },
    {
     "key": "paper_plane",
     "name": "종이비행기",
     "x": 66.2,
     "y": 10.7,
     "r": 6.0,
     "hint": "하늘 오른쪽, 점선을 그리며 날아가는 하얀 날개를 찾아보세요. 하나뿐이에요.",
     "line": "종이비행기가 먼저 길을 안내하네요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p1_paper_plane.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p1_paper_plane.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p1_paper_plane_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p1_paper_plane_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "drag",
    "stamp": "🌙",
    "x": 17.2,
    "y": 77.2,
    "r": 13.0,
    "fromX": 66.8,
    "fromY": 78.0,
    "prompt": "하얀 봉투를 빨간 우체통 쪽으로 끌어다 놓아 보세요.",
    "success": "첫 번째 문장 조각을 모았어요 — ‘오늘도’",
    "fragment": "오늘도"
   },
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "토끼 우체부",
    "cx": 45.0,
    "cy": 65.0
   },
   "audio": {
    "f": "themes/moonlight_postoffice/audio/f/p1.mp3",
    "m": "themes/moonlight_postoffice/audio/m/p1.mp3"
   },
   "congratsAudio": {
    "f": "themes/moonlight_postoffice/audio/f/p1_congrats.mp3",
    "m": "themes/moonlight_postoffice/audio/m/p1_congrats.mp3"
   }
  },
  {
   "id": "moonlight_postoffice_p2",
   "title": "산을 넘는 밤길",
   "image": "themes/moonlight_postoffice/p2.jpg",
   "story": [
    "산길은 어제보다 더 길게 느껴졌어요. 오르막에서는 숨이 차고, 내리막에서는 다리가 후들거렸지요.",
    "그래도 토끼는 한 걸음씩 걸었어요. 어제의 자기가 이 길을 지나왔듯, 오늘의 자기도 지나가고 있었어요."
   ],
   "congrats": "네 가지를 다 찾았어요! 산을 거의 다 넘었어요.",
   "items": [
    {
     "key": "pine",
     "name": "큰 소나무",
     "x": 18.0,
     "y": 40.0,
     "r": 8.0,
     "hint": "길 왼쪽에 혼자 키 크게 선 나무를 찾아보세요.",
     "line": "큰 소나무 아래를 지나가요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p2_pine.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p2_pine.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p2_pine_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p2_pine_hint.mp3"
     }
    },
    {
     "key": "firefly",
     "name": "반딧불 무리",
     "x": 74.7,
     "y": 63.3,
     "r": 7.0,
     "hint": "길 오른쪽 풀숲에서 노랗게 깜빡이는 빛 무리를 찾아보세요.",
     "line": "반딧불이 길을 밝혀 주네요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p2_firefly.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p2_firefly.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p2_firefly_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p2_firefly_hint.mp3"
     }
    },
    {
     "key": "star",
     "name": "가장 밝은 별",
     "x": 54.6,
     "y": 12.1,
     "r": 5.5,
     "hint": "하늘 한가운데서 제일 크게 반짝이는 빛을 찾아보세요.",
     "line": "가장 밝은 별이 방향을 알려 줘요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p2_star.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p2_star.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p2_star_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p2_star_hint.mp3"
     }
    },
    {
     "key": "mushroom",
     "name": "빨간 버섯",
     "x": 87.0,
     "y": 83.6,
     "r": 6.0,
     "hint": "오른쪽 아래 풀 사이에 모인 빨간 모자들을 찾아보세요.",
     "line": "빨간 버섯들이 옹기종기 모여 있어요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p2_mushroom.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p2_mushroom.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p2_mushroom_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p2_mushroom_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "tap",
    "stamp": "⭐",
    "x": 74.7,
    "y": 63.3,
    "r": 14.0,
    "prompt": "반딧불 무리를 눌러 빛을 모아 보세요.",
    "success": "두 번째 문장 조각을 모았어요 — ‘많이’",
    "fragment": "많이"
   },
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "토끼 우체부",
    "cx": 45.0,
    "cy": 65.0
   },
   "audio": {
    "f": "themes/moonlight_postoffice/audio/f/p2.mp3",
    "m": "themes/moonlight_postoffice/audio/m/p2.mp3"
   },
   "congratsAudio": {
    "f": "themes/moonlight_postoffice/audio/f/p2_congrats.mp3",
    "m": "themes/moonlight_postoffice/audio/m/p2_congrats.mp3"
   }
  },
  {
   "id": "moonlight_postoffice_p3",
   "title": "강을 건너는 배",
   "image": "themes/moonlight_postoffice/p3.jpg",
   "story": [
    "강을 건너는 동안 토끼는 물결에 비친 자기 얼굴을 보았어요. 조금 지치고, 조금 졸린 얼굴이었지요.",
    "‘저 얼굴이 오늘 하루를 다 버텨 냈구나.’ 토끼는 괜히 코끝이 찡해졌어요."
   ],
   "congrats": "네 가지를 다 찾았어요! 강을 다 건넜어요.",
   "items": [
    {
     "key": "lantern",
     "name": "둥근 등불",
     "x": 54.3,
     "y": 58.4,
     "r": 6.0,
     "hint": "배 앞쪽에 매달려 따뜻하게 빛나는 둥근 빛을 찾아보세요.",
     "line": "둥근 등불이 물길을 밝혀 줘요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p3_lantern.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p3_lantern.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p3_lantern_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p3_lantern_hint.mp3"
     }
    },
    {
     "key": "fish",
     "name": "뛰어오른 물고기",
     "x": 83.7,
     "y": 63.7,
     "r": 5.5,
     "hint": "배 오른쪽 물 위로 폴짝 뛰어오른 친구를 찾아보세요.",
     "line": "물고기가 인사하듯 뛰어올랐어요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p3_fish.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p3_fish.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p3_fish_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p3_fish_hint.mp3"
     }
    },
    {
     "key": "reed",
     "name": "갈대",
     "x": 15.5,
     "y": 66.5,
     "r": 7.0,
     "hint": "왼쪽 물가에서 키 크게 흔들리는 풀숲을 찾아보세요.",
     "line": "갈대가 바람에 살랑거려요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p3_reed.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p3_reed.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p3_reed_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p3_reed_hint.mp3"
     }
    },
    {
     "key": "moon_reflection",
     "name": "물 위의 달빛",
     "x": 76.5,
     "y": 80.8,
     "r": 6.5,
     "hint": "물 위에 길게 반짝이며 흔들리는 빛줄기를 찾아보세요.",
     "line": "물 위의 달빛이 반짝반짝 흔들려요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p3_moon_reflection.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p3_moon_reflection.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p3_moon_reflection_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p3_moon_reflection_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "tap",
    "stamp": "🌊",
    "x": 76.5,
    "y": 80.8,
    "r": 14.0,
    "prompt": "물 위의 달빛을 눌러 물결을 일으켜 보세요.",
    "success": "세 번째 문장 조각을 모았어요 — ‘애썼어’",
    "fragment": "애썼어"
   },
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "토끼 우체부",
    "cx": 45.0,
    "cy": 65.0
   },
   "audio": {
    "f": "themes/moonlight_postoffice/audio/f/p3.mp3",
    "m": "themes/moonlight_postoffice/audio/m/p3.mp3"
   },
   "congratsAudio": {
    "f": "themes/moonlight_postoffice/audio/f/p3_congrats.mp3",
    "m": "themes/moonlight_postoffice/audio/m/p3_congrats.mp3"
   }
  },
  {
   "id": "moonlight_postoffice_p4",
   "title": "집에 도착한 밤",
   "image": "themes/moonlight_postoffice/p4.jpg",
   "story": [
    "드디어 집에 닿았어요. 토끼가 하얀 소식을 다시 들자, 흐릿하던 받는 사람 이름이 또렷하게 보였어요. 자기 이름이었지요.",
    "남의 소식이 아니었어요. 어제의 토끼가, 오늘을 버텨 낼 오늘의 토끼에게 보낸 위로였답니다."
   ],
   "congrats": "네 가지를 다 찾았어요! 이제 소식을 열어 볼까요?",
   "items": [
    {
     "key": "window_light",
     "name": "둥근 창문",
     "x": 81.1,
     "y": 22.0,
     "r": 8.0,
     "hint": "오른쪽 벽 위, 달이 보이는 둥근 창을 찾아보세요.",
     "line": "둥근 창문 너머로 달이 보여요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p4_window_light.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p4_window_light.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p4_window_light_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p4_window_light_hint.mp3"
     }
    },
    {
     "key": "teacup",
     "name": "찻잔",
     "x": 35.5,
     "y": 59.9,
     "r": 5.5,
     "hint": "탁자 위, 파란 꽃무늬가 그려진 작은 잔을 찾아보세요.",
     "line": "따뜻한 찻잔이 기다리고 있었네요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p4_teacup.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p4_teacup.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p4_teacup_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p4_teacup_hint.mp3"
     }
    },
    {
     "key": "bed",
     "name": "파란 이불 침대",
     "x": 73.0,
     "y": 60.0,
     "r": 7.0,
     "hint": "방 오른쪽, 파란 이불이 덮인 잠자리를 찾아보세요.",
     "line": "파란 이불 침대가 포근해 보여요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p4_bed.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p4_bed.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p4_bed_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p4_bed_hint.mp3"
     }
    },
    {
     "key": "cat_home",
     "name": "자는 고양이",
     "x": 76.8,
     "y": 84.4,
     "r": 6.5,
     "hint": "잠자리 아래 바닥에서 동그랗게 말고 자는 친구를 찾아보세요.",
     "line": "고양이는 벌써 꿈나라예요.",
     "audio": {
      "f": "themes/moonlight_postoffice/audio/f/p4_cat_home.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p4_cat_home.mp3"
     },
     "hintAudio": {
      "f": "themes/moonlight_postoffice/audio/f/p4_cat_home_hint.mp3",
      "m": "themes/moonlight_postoffice/audio/m/p4_cat_home_hint.mp3"
     }
    }
   ],
   "game": {
    "type": "tap",
    "stamp": "💌",
    "x": 46.8,
    "y": 55.3,
    "r": 13.0,
    "prompt": "토끼가 든 하얀 봉투를 눌러 열어 보세요. 문장 조각을 다 모았다면, 받는 사람 이름을 넣고 편지가 열려요.",
    "success": "편지가 열렸어요 — ‘오늘도 많이 애썼어. 내일의 내가.’",
    "fragment": "오늘도 많이 애썼어. 내일의 내가.",
    "nameInput": {
     "essential": true,
     "spec": "soul.nameInput 참조",
     "timing": "편지 열기 직전"
    }
   },
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "토끼 우체부",
    "cx": 45.0,
    "cy": 65.0
   },
   "audio": {
    "f": "themes/moonlight_postoffice/audio/f/p4.mp3",
    "m": "themes/moonlight_postoffice/audio/m/p4.mp3"
   },
   "congratsAudio": {
    "f": "themes/moonlight_postoffice/audio/f/p4_congrats.mp3",
    "m": "themes/moonlight_postoffice/audio/m/p4_congrats.mp3"
   }
  }
 ],
 "version": "7.0",
 "soul": {
  "theme": "편지는 '내일의 나'에게 가는 것이 아니라, 오늘 하루를 버텨 낸 '오늘의 나'에게 어제의 내가 미리 보낸 위로였다.",
  "twist": "토끼는 남의 편지를 배달한다고 믿고 산과 강을 건너지만, 집에 닿아 보니 받는 사람 이름은 자기 이름이었다.",
  "reading": {
   "child": "따뜻한 칭찬 — 오늘도 많이 애썼다는 응원",
   "adult": "하루를 버텨 낸 사람에게 닿는 위로 — 어제의 내가 오늘의 나를 미리 안아 주는 문장"
  },
  "fragments": [
   {
    "page": 1,
    "fragment": "오늘도",
    "meaning": "하루가 또 시작되고, 또 지나갔다는 첫 마디"
   },
   {
    "page": 2,
    "fragment": "많이",
    "meaning": "산길을 넘는 동안 쌓인 수고의 무게"
   },
   {
    "page": 3,
    "fragment": "애썼어",
    "meaning": "물결에 비친 지친 얼굴을 알아봐 주는 말"
   },
   {
    "page": 4,
    "fragment": "오늘도 많이 애썼어. 내일의 내가.",
    "meaning": "어제의 내가 오늘의 나에게 보낸 위로의 완성"
   }
  ],
  "fullSentence": "오늘도 많이 애썼어. 내일의 내가.",
  "blankLetter": {
   "inEnding": true,
   "template": "내일의 당신에게. 오늘도 많이 애썼어. 어제의 내가.",
   "howToRead": "이름 입력을 건너뛴 독자를 위한 기본 편지. 받는 사람은 '당신', 보내는 사람은 '내'로 채워 읽고, 편지 카드의 [이름 바꾸기]로 내 이름을 넣을 수 있다.",
   "requiresAppChange": false,
   "role": "건너뛰기 폴백"
  },
  "nameInput": {
   "essential": true,
   "timing": "마지막 쪽(p4) 봉투 터치로 편지를 열기 직전. 저장된 이름이 있으면 입력 화면을 건너뛰고 바로 편지를 연다.",
   "label": "받는 사람 이름",
   "placeholder": "예: 지민, 엄마, 아들",
   "helpText": "자기 이름이나 가족 이름을 넣어 보세요. 한 번 넣으면 이 기기가 기억해요.",
   "confirmLabel": "이 이름으로 편지 열기",
   "skipLabel": "건너뛰기",
   "maxLength": 20,
   "trim": true,
   "storageKey": "moonlight_postoffice_recipient_name",
   "storage": "기기 로컬 저장소에만 저장. 서버 업로드·전송 없음.",
   "template": "내일의 {name}에게. 오늘도 많이 애썼어. 어제의 {name}{이가}.",
   "fallbackTemplate": "내일의 당신에게. 오늘도 많이 애썼어. 어제의 내가.",
   "allowSkip": true,
   "skipBehavior": "‘당신’과 ‘내’가 들어간 기본 편지로 진행한다. 건너뛴 사실은 저장하지 않으므로 다음 완성 때 다시 한 번만 물어본다. 빠르게 넘기는 독자를 막지 않는다.",
   "rememberRule": "한 번 입력하면 저장해 다음 방문·재실행 때 자동 채움하고 다시 묻지 않는다(한 번 입력한 것은 기억해 같은 일을 다시 시키지 않기).",
   "changeAndDelete": "편지 카드에 '이름 바꾸기'와 '이름 지우기'를 둔다. 바꾸면 저장값을 교체하고, 지우면 저장값을 삭제해 다음 완성 때 다시 입력받는다.",
   "emptyInput": "공백만 입력하면 건너뛰기와 같게 처리한다.",
   "notice": "편지를 열기 전에 받는 사람 이름을 한 번 넣어 보세요. 한 번 넣은 이름은 기기가 기억해서 다음에는 다시 묻지 않아요. 넣지 않고 건너뛰면 ‘당신’과 ‘내’가 들어간 기본 편지로 그대로 읽을 수 있어요.",
   "particleRule": "{이가}는 이름 마지막 글자의 받침 유무로 자동 선택한다. 받침이 있으면 \"이가\", 없으면 \"가\"를 붙인다. 한글 음절이 아닌 글자로 끝나면 \"가\"를 기본값으로 쓴다.",
   "particleExamples": [
    "지민 → 어제의 지민이가",
    "엄마 → 어제의 엄마가",
    "아들 → 어제의 아들이가",
    "지수 → 어제의 지수가",
    "(빈 이름/건너뛰기) → 어제의 내가"
   ],
   "alternativeTemplate": "내일의 {name}에게. 오늘도 많이 애썼어. 어제의 내가.",
   "alternativeNote": "더 자연스러운 대안: 보내는 사람을 \"어제의 내가\"로 고정하면 이름 조사 문제 자체가 사라지고, 어제의 내가 오늘의 나에게 보냈다는 반전도 더 또렷해진다. 기본 템플릿은 조사 자동 처리를 유지하되, 앱에서 이 대안 템플릿을 선택해도 된다."
  }
 },
 "endingNotice": "편지를 열기 전에 받는 사람 이름을 한 번 넣어 보세요. 한 번 넣은 이름은 기기가 기억해서 다음에는 다시 묻지 않아요. 넣지 않고 건너뛰면 ‘당신’과 ‘내’가 들어간 기본 편지로 그대로 읽을 수 있어요.",
 "introAudio": {
  "f": "themes/moonlight_postoffice/audio/f/intro.mp3",
  "m": "themes/moonlight_postoffice/audio/m/intro.mp3"
 },
 "endingAudio": {
  "f": "themes/moonlight_postoffice/audio/f/ending.mp3",
  "m": "themes/moonlight_postoffice/audio/m/ending.mp3"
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
    # shelves 는 문자열 배열이어야 한다(객체 {name:...} 금지 — v7 원본 스크립트 버그).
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
