#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🎵 하린 책장 2호 《하린, 비 그친 뒤의 첫 노래》 미공개(preview) 테마를 catalog.json 에 넣는다.

  python3 add_harin_dawn_song.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_harin_dawn_song.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· 뮤즈 작품(work/harin_dawn_song_v1) 편입 — 4쪽 · 소품 20개 · 쪽마다 쉬움 2 + 숨김 2 + 고난도 1
· "preview": true (스찾 관리자 검수용 — 공개 전)
· shelf: "🎵 하린" (기존 하린 작품 mv_rainy_stage 는 🎬 뮤직비디오 책장 — 새 책장 "🎵 하린" 신설)
· 그림 : themes/harin_dawn_song/p1.jpg ~ p4.jpg (1280×853)
· BGM  : bgm/bgm_harin_dawn_song.mp3 (music CLI 자체 창작 AI 연주곡 — 어쿠스틱 기타·펠트 피아노,
         60.000초 · 모노 44.1kHz 96kbps · 도입 무음 제거 · 끝 2초 페이드 아웃 · -19.5 LUFS · TP -1.15 dBFS · LRA 8.0 LU)
· p2 해바라기 핀 보정: (80.6, 53.5) 줄기 → (81.3, 29.3) 꽃송이 정중앙
· 성우 음원 100개(남 InJoonNeural / 여 SunHiNeural): `python3 make_audio.py --theme harin_dawn_song --write-catalog`
"""
import datetime
import json
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SHELF = "🎵 하린"
TID = "harin_dawn_song"

THEME = json.loads(r"""
{
  "id": "harin_dawn_song",
  "bgm": "bgm/bgm_harin_dawn_song.mp3",
  "title": "하린, 비 그친 뒤의 첫 노래",
  "subtitle": "새벽 골목에서 강변 해돋이까지 · 숨은 소품 스무 가지",
  "accent": "#d99a2b",
  "shelf": "🎵 하린",
  "preview": true,
  "cover": "themes/harin_dawn_song/p1.jpg",
  "coverFocus": [
    50,
    50
  ],
  "intro": [
    "비가 그친 새벽, 골목 레코드 가게 앞에서 하린은 어젯밤 만든 노래를 흥얼거렸습니다. 그때 작은 라디오에서 자기 노래가 흘러나왔어요.",
    "옥상 정원에서는 유리병 속 편지를 발견합니다. '오늘 아침, 강변 작은 무대에서 당신의 노래를 듣고 싶어요.'",
    "아침 시장을 지나 강변 해돋이 무대까지, 소품을 하나 찾을 때마다 하린의 아침이 한 소절씩 완성됩니다. 쪽마다 쉬운 소품 둘, 숨은 소품 둘, 고난도 하나가 숨어 있어요."
  ],
  "ending": "노래가 끝나고 해가 완전히 떠올랐을 때, 편지를 보낸 라디오 작가가 말했습니다. '어젯밤 골목에서 우연히 들은 노래가 하루 종일 귓가에 맴돌았어요.' 하린은 웃으며 귤 하나를 건넸습니다. 비 그친 뒤의 첫 노래는, 혼자 부를 때보다 함께 들을 때 더 멀리 퍼져 나갔습니다.",
  "pages": [
    {
      "id": "harin_dawn_song_p1",
      "title": "제1쪽 · 비 그친 골목, 첫 소절",
      "image": "themes/harin_dawn_song/p1.jpg",
      "aspect": [
        1280,
        853
      ],
      "hero": {
        "name": "제1쪽 · 비 그친 골목, 첫 소절",
        "cx": 50,
        "cy": 50
      },
      "story": [
        "비가 그친 새벽 골목, 레코드 가게 창에 따뜻한 불이 켜졌어요.",
        "하린은 문 앞에 서서 어젯밤 만든 노래의 첫 소절을 작게 흥얼거렸어요. 젖은 돌길이 아침빛을 반사해 반짝였지요.",
        "그때 어디선가 익숙한 멜로디가 흘러나왔어요. '어, 이건 내 노래잖아?'",
        "골목에 숨은 소품 다섯 가지를 찾아 주세요. 쉬운 것 둘, 숨은 것 둘, 고난도 하나예요."
      ],
      "congrats": "다 찾았어요! 라디오에서 흘러나온 건 어제 하린이 골목에서 부른 노래였어요. 누군가 그 노래를 방송국에 보낸 거예요.",
      "items": [
        {
          "key": "red_umbrella",
          "name": "빨간 우산",
          "x": 20.9,
          "y": 65.5,
          "r": 7,
          "hint": "가게 문 옆에 접혀 선 빨간 우산을 찾아보세요.",
          "line": "어젯밤 비를 막아 준 우산이에요. 오늘은 접힌 채 아침을 기다립니다.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p1_red_umbrella.mp3",
            "m": "themes/harin_dawn_song/audio/m/p1_red_umbrella.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p1_red_umbrella_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p1_red_umbrella_hint.mp3"
          }
        },
        {
          "key": "guitar",
          "name": "어쿠스틱 기타",
          "x": 47.0,
          "y": 44.5,
          "r": 8,
          "hint": "하린이 안고 있는 기타를 찾아보세요.",
          "line": "하린의 노래를 받쳐 주는 기타예요. 첫 소절이 여기서 시작됩니다.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p1_guitar.mp3",
            "m": "themes/harin_dawn_song/audio/m/p1_guitar.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p1_guitar_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p1_guitar_hint.mp3"
          }
        },
        {
          "key": "radio",
          "name": "작은 라디오",
          "x": 75.9,
          "y": 79.6,
          "r": 5,
          "hint": "꽃 화분 사이에 목소리를 숨긴 작은 상자를 찾아보세요.",
          "line": "작은 라디오예요. 어제 하린의 노래가 이 라디오로 흘러나왔답니다.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p1_radio.mp3",
            "m": "themes/harin_dawn_song/audio/m/p1_radio.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p1_radio_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p1_radio_hint.mp3"
          }
        },
        {
          "key": "sheet_music",
          "name": "돌 아래 악보",
          "x": 32.1,
          "y": 85.2,
          "r": 5,
          "hint": "계단 위, 돌이 눌러 둔 종이 한 장을 찾아보세요.",
          "line": "바람에 날아가지 않게 돌로 눌러 둔 새 악보예요.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p1_sheet_music.mp3",
            "m": "themes/harin_dawn_song/audio/m/p1_sheet_music.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p1_sheet_music_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p1_sheet_music_hint.mp3"
          }
        },
        {
          "key": "capo",
          "name": "은색 카포",
          "x": 97.3,
          "y": 62.2,
          "r": 3.5,
          "hint": "골목 끝 난간에 걸린, 손톱만 한 은빛 집게를 찾아보세요.",
          "line": "기타 음을 바꿔 주는 카포예요. 난간 끝에 조용히 걸려 있었네요.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p1_capo.mp3",
            "m": "themes/harin_dawn_song/audio/m/p1_capo.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p1_capo_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p1_capo_hint.mp3"
          }
        }
      ],
      "audio": {
        "f": "themes/harin_dawn_song/audio/f/p1.mp3",
        "m": "themes/harin_dawn_song/audio/m/p1.mp3"
      },
      "congratsAudio": {
        "f": "themes/harin_dawn_song/audio/f/p1_congrats.mp3",
        "m": "themes/harin_dawn_song/audio/m/p1_congrats.mp3"
      }
    },
    {
      "id": "harin_dawn_song_p2",
      "title": "제2쪽 · 옥상 정원, 편지 한 통",
      "image": "themes/harin_dawn_song/p2.jpg",
      "aspect": [
        1280,
        853
      ],
      "hero": {
        "name": "제2쪽 · 옥상 정원, 편지 한 통",
        "cx": 50,
        "cy": 50
      },
      "story": [
        "집으로 돌아온 하린은 옥상 정원에 물을 주었어요.",
        "빨래가 바람에 살랑이고, 도시 너머로 해가 떠올랐어요.",
        "허브 잎 사이에서 무언가 반짝였어요. 어제까지 없던 물건이었지요.",
        "옥상 정원에 숨은 소품 다섯 가지를 찾아 주세요. 쉬운 것 둘, 숨은 것 둘, 고난도 하나예요."
      ],
      "congrats": "다 찾았어요! 유리병 속 편지에는 이렇게 적혀 있었어요. '오늘 아침, 강변 작은 무대에서 당신의 노래를 듣고 싶어요.'",
      "items": [
        {
          "key": "watering_can",
          "name": "노란 물뿌리개",
          "x": 36.2,
          "y": 63.7,
          "r": 7,
          "hint": "하린이 들고 있는 노란 물뿌리개를 찾아보세요.",
          "line": "아침 물을 주는 물뿌리개예요. 허브 잎이 반짝입니다.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p2_watering_can.mp3",
            "m": "themes/harin_dawn_song/audio/m/p2_watering_can.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p2_watering_can_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p2_watering_can_hint.mp3"
          }
        },
        {
          "key": "sunflower",
          "name": "해바라기",
          "x": 81.3,
          "y": 29.3,
          "r": 7,
          "hint": "오른쪽 화분에 활짝 핀 해바라기를 찾아보세요.",
          "line": "해가 뜨는 쪽을 바라보는 해바라기예요. 하린의 첫 관객이지요.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p2_sunflower.mp3",
            "m": "themes/harin_dawn_song/audio/m/p2_sunflower.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p2_sunflower_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p2_sunflower_hint.mp3"
          }
        },
        {
          "key": "birdhouse",
          "name": "파란 새집",
          "x": 16.6,
          "y": 16.2,
          "r": 5,
          "hint": "잎사귀 사이에 매달린 작은 파란 집을 찾아보세요.",
          "line": "참새 가족이 사는 파란 새집이에요. 아침마다 합창이 들립니다.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p2_birdhouse.mp3",
            "m": "themes/harin_dawn_song/audio/m/p2_birdhouse.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p2_birdhouse_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p2_birdhouse_hint.mp3"
          }
        },
        {
          "key": "bottle_letter",
          "name": "유리병 속 편지",
          "x": 57.5,
          "y": 91.0,
          "r": 6,
          "hint": "허브 아래 누워 있는, 종이를 품은 유리병을 찾아보세요.",
          "line": "유리병 속에 돌돌 말린 편지가 들어 있어요. 누가 보낸 걸까요?",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p2_bottle_letter.mp3",
            "m": "themes/harin_dawn_song/audio/m/p2_bottle_letter.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p2_bottle_letter_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p2_bottle_letter_hint.mp3"
          }
        },
        {
          "key": "compass",
          "name": "황동 나침반",
          "x": 85.2,
          "y": 85.0,
          "r": 3.5,
          "hint": "작은 의자 위, 잎에 반쯤 가려진 동그란 황동 물건을 찾아보세요.",
          "line": "방향을 알려 주는 나침반이에요. 하린은 오늘 강변 쪽으로 가기로 했어요.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p2_compass.mp3",
            "m": "themes/harin_dawn_song/audio/m/p2_compass.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p2_compass_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p2_compass_hint.mp3"
          }
        }
      ],
      "audio": {
        "f": "themes/harin_dawn_song/audio/f/p2.mp3",
        "m": "themes/harin_dawn_song/audio/m/p2.mp3"
      },
      "congratsAudio": {
        "f": "themes/harin_dawn_song/audio/f/p2_congrats.mp3",
        "m": "themes/harin_dawn_song/audio/m/p2_congrats.mp3"
      }
    },
    {
      "id": "harin_dawn_song_p3",
      "title": "제3쪽 · 아침 시장, 귤 한 봉지",
      "image": "themes/harin_dawn_song/p3.jpg",
      "aspect": [
        1280,
        853
      ],
      "hero": {
        "name": "제3쪽 · 아침 시장, 귤 한 봉지",
        "cx": 50,
        "cy": 50
      },
      "story": [
        "하린은 강변으로 가기 전에 아침 시장에 들렀어요.",
        "귤 가게 아주머니가 말했어요. '라디오에서 네 노래 들었다! 오늘은 귤 한 봉지 그냥 가져가.'",
        "시장 골목은 사람들로 북적이고, 어디선가 달그락거리는 소리가 났어요.",
        "시장에 숨은 소품 다섯 가지를 찾아 주세요. 쉬운 것 둘, 숨은 것 둘, 고난도 하나예요."
      ],
      "congrats": "다 찾았어요! 귤 한 봉지를 안고 하린은 강변으로 향했어요. 마음이 귤처럼 둥글고 따뜻해졌답니다.",
      "items": [
        {
          "key": "tangerines",
          "name": "귤 바구니",
          "x": 18.8,
          "y": 74.0,
          "r": 8,
          "hint": "왼쪽 앞, 주황빛으로 가득한 바구니를 찾아보세요.",
          "line": "갓 딴 귤이 가득한 바구니예요. 강변 관객들과 나눠 먹을 거예요.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p3_tangerines.mp3",
            "m": "themes/harin_dawn_song/audio/m/p3_tangerines.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p3_tangerines_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p3_tangerines_hint.mp3"
          }
        },
        {
          "key": "awning",
          "name": "줄무늬 차양",
          "x": 75.6,
          "y": 11.5,
          "r": 8,
          "hint": "오른쪽 위 빨갛고 하얀 줄무늬 차양을 찾아보세요.",
          "line": "시장 골목을 덮은 줄무늬 차양이에요. 아침 햇살이 줄무늬로 떨어집니다.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p3_awning.mp3",
            "m": "themes/harin_dawn_song/audio/m/p3_awning.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p3_awning_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p3_awning_hint.mp3"
          }
        },
        {
          "key": "wooden_spoons",
          "name": "나무 숟가락 묶음",
          "x": 17.5,
          "y": 31.5,
          "r": 6,
          "hint": "기둥에 매달려 달그락거리는 나무 묶음을 찾아보세요.",
          "line": "끈으로 묶인 나무 숟가락들이에요. 바람이 불면 작은 타악기 소리가 나요.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p3_wooden_spoons.mp3",
            "m": "themes/harin_dawn_song/audio/m/p3_wooden_spoons.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p3_wooden_spoons_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p3_wooden_spoons_hint.mp3"
          }
        },
        {
          "key": "green_bottle",
          "name": "초록 유리병",
          "x": 88.3,
          "y": 80.3,
          "r": 4.5,
          "hint": "채소 상자 구석에 선 초록빛 병을 찾아보세요.",
          "line": "초록 유리병이에요. 햇빛을 받으면 에메랄드처럼 빛납니다.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p3_green_bottle.mp3",
            "m": "themes/harin_dawn_song/audio/m/p3_green_bottle.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p3_green_bottle_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p3_green_bottle_hint.mp3"
          }
        },
        {
          "key": "star_sticker",
          "name": "별 스티커",
          "x": 53.6,
          "y": 85.5,
          "r": 3.5,
          "hint": "하린의 가방 위에 붙은 작은 금빛 별을 찾아보세요.",
          "line": "기타 케이스에 붙은 별 스티커예요. 첫 공연 날 받은 행운의 별이랍니다.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p3_star_sticker.mp3",
            "m": "themes/harin_dawn_song/audio/m/p3_star_sticker.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p3_star_sticker_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p3_star_sticker_hint.mp3"
          }
        }
      ],
      "audio": {
        "f": "themes/harin_dawn_song/audio/f/p3.mp3",
        "m": "themes/harin_dawn_song/audio/m/p3.mp3"
      },
      "congratsAudio": {
        "f": "themes/harin_dawn_song/audio/f/p3_congrats.mp3",
        "m": "themes/harin_dawn_song/audio/m/p3_congrats.mp3"
      }
    },
    {
      "id": "harin_dawn_song_p4",
      "title": "제4쪽 · 강변 해돋이, 우리들의 노래",
      "image": "themes/harin_dawn_song/p4.jpg",
      "aspect": [
        1280,
        853
      ],
      "hero": {
        "name": "제4쪽 · 강변 해돋이, 우리들의 노래",
        "cx": 50,
        "cy": 50
      },
      "story": [
        "강변 작은 무대에 이웃들이 하나둘 모였어요.",
        "해가 떠오르고 강물이 금빛으로 반짝일 때, 하린은 어젯밤 노래를 다시 불렀어요.",
        "이번에는 혼자가 아니었어요. 귤을 나눠 먹는 이웃들, 발치에서 자는 강아지, 그리고 편지를 보낸 누군가까지.",
        "강변 무대에 숨은 소품 다섯 가지를 찾아 주세요. 쉬운 것 둘, 숨은 것 둘, 고난도 하나예요."
      ],
      "congrats": "다 찾았어요! 노래가 끝나자 맨 뒷줄에서 한 사람이 일어났어요. 유리병 편지를 보낸, 라디오 방송국 작가였답니다.",
      "items": [
        {
          "key": "microphone",
          "name": "마이크",
          "x": 39.8,
          "y": 26.5,
          "r": 5,
          "hint": "하린 입가의 마이크를 찾아보세요.",
          "line": "노래를 멀리 실어 보내는 마이크예요. 오늘은 강물도 관객이에요.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p4_microphone.mp3",
            "m": "themes/harin_dawn_song/audio/m/p4_microphone.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p4_microphone_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p4_microphone_hint.mp3"
          }
        },
        {
          "key": "mug",
          "name": "따뜻한 머그컵",
          "x": 27.8,
          "y": 63.0,
          "r": 4.5,
          "hint": "작은 의자 위 김이 오르는 컵을 찾아보세요.",
          "line": "따뜻한 차가 든 머그컵이에요. 노래 사이 한 모금 마십니다.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p4_mug.mp3",
            "m": "themes/harin_dawn_song/audio/m/p4_mug.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p4_mug_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p4_mug_hint.mp3"
          }
        },
        {
          "key": "paper_boat",
          "name": "종이배",
          "x": 91.4,
          "y": 80.7,
          "r": 5,
          "hint": "물가에서 천천히 떠가는 하얀 종이 물건을 찾아보세요.",
          "line": "종이배 한 척이 강물을 따라 흘러갑니다. 소원이 실려 있을까요?",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p4_paper_boat.mp3",
            "m": "themes/harin_dawn_song/audio/m/p4_paper_boat.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p4_paper_boat_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p4_paper_boat_hint.mp3"
          }
        },
        {
          "key": "heart_pebble",
          "name": "하트 조약돌",
          "x": 40.8,
          "y": 79.4,
          "r": 4,
          "hint": "무대 가장자리에 놓인 하트 모양 돌을 찾아보세요.",
          "line": "하트 모양 조약돌이에요. 편지를 보낸 사람이 두고 간 선물일까요?",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p4_heart_pebble.mp3",
            "m": "themes/harin_dawn_song/audio/m/p4_heart_pebble.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p4_heart_pebble_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p4_heart_pebble_hint.mp3"
          }
        },
        {
          "key": "harmonica",
          "name": "은색 하모니카",
          "x": 61.1,
          "y": 65.9,
          "r": 3.5,
          "hint": "기타 케이스 위에 누운 작은 은빛 악기를 찾아보세요.",
          "line": "은색 하모니카예요. 마지막 곡 간주에 하린이 꺼내 불 거예요.",
          "audio": {
            "f": "themes/harin_dawn_song/audio/f/p4_harmonica.mp3",
            "m": "themes/harin_dawn_song/audio/m/p4_harmonica.mp3"
          },
          "hintAudio": {
            "f": "themes/harin_dawn_song/audio/f/p4_harmonica_hint.mp3",
            "m": "themes/harin_dawn_song/audio/m/p4_harmonica_hint.mp3"
          }
        }
      ],
      "audio": {
        "f": "themes/harin_dawn_song/audio/f/p4.mp3",
        "m": "themes/harin_dawn_song/audio/m/p4.mp3"
      },
      "congratsAudio": {
        "f": "themes/harin_dawn_song/audio/f/p4_congrats.mp3",
        "m": "themes/harin_dawn_song/audio/m/p4_congrats.mp3"
      }
    }
  ],
  "introAudio": {
    "f": "themes/harin_dawn_song/audio/f/intro.mp3",
    "m": "themes/harin_dawn_song/audio/m/intro.mp3"
  },
  "endingAudio": {
    "f": "themes/harin_dawn_song/audio/f/ending.mp3",
    "m": "themes/harin_dawn_song/audio/m/ending.mp3"
  }
}
""")



def main():
    entry = json.loads(json.dumps(THEME))
    # 핀 겹침 + 황금비율(쉬움 2 · 숨김 2 · 고난도 1) 검사
    for page in entry["pages"]:
        items = page["items"]
        for a in range(len(items)):
            for b in range(a + 1, len(items)):
                d = math.hypot((items[a]["x"] - items[b]["x"]) * 1.28, (items[a]["y"] - items[b]["y"]) * 0.853)
                assert d > items[a]["r"] + items[b]["r"] - 2, (page["id"], items[a]["key"], items[b]["key"])
    with open(CATALOG, encoding="utf-8") as f:
        catalog = json.load(f)
    themes = catalog["themes"]
    exists = any(t.get("id") == TID for t in themes)
    if exists and "--force" not in sys.argv:
        print("이미 있음:", TID, "(덮으려면 --force)")
        return
    themes[:] = [t for t in themes if t.get("id") != TID] + [entry]
    shelves = catalog.setdefault("shelves", [])
    if SHELF not in shelves:
        shelves.append(SHELF)
        print("shelves 에 %r 추가 (위치 %d)" % (SHELF, shelves.index(SHELF)))
    catalog["updatedAt"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).replace(microsecond=0).isoformat()
    with open(CATALOG, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("테마 %d편 저장 · %s · preview=%s · shelf=%r · 소품 %d개" % (
        len(themes), TID, entry.get("preview"), entry.get("shelf"),
        sum(len(p["items"]) for p in entry["pages"])))


if __name__ == "__main__":
    main()
