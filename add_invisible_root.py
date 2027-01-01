#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《보이지 않는 뿌리》 v3 (미공개 preview:true · 🌿 마음 동화) 테마를 catalog.json 에 넣는다.

  python3 add_invisible_root.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_invisible_root.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· 뮤즈 제작 v3(invisible-root-v3.zip): 표지+내지 4쪽+엔딩 그림 6장 · 소품 20개(쪽당 쉬움 2+숨김 2+고난도 1)
  — p1 바람이 부는 언덕: 날아간 빨간 모자·넘어진 화분·흔들리는 작은 나무·바람개비·무당벌레
  — p2 흔들려도 서 있는 이유: 작은 삽·파란 물뿌리개·드러난 뿌리 한 가닥·지렁이·개미
  — p3 보이지 않는 일: 물방울·새싹·흙 속 뿌리망·작은 돌·뿌리 끝 흰 점
  — p4 다시 바람이 불어도: 빨간 모자·작은 나무·벤치·구름·작은 새
· "preview": true (스찾 관리자 검수 전까지 비공개) · creator: 뮤즈 · shelf: "🌿 마음 동화"
· 그림 : themes/invisible_root/cover.jpg · p1.jpg ~ p4.jpg · ending.jpg (2048×1152)
· BGM  : bgm/bgm_invisible_root.mp3 (오하 스타일 자체 합성 · 펠트 피아노·하프·윈드차임 · 100% 창작 멜로디,
         60.000초 · 모노 44.1kHz 96kbps · -15.0 LUFS · TP -1.4 dBFS · 도입 무음 0 · 끝 1.5초 페이드)
· 성우 : make_audio.py --theme invisible_root --write-catalog
         (해설 f SunHiNeural / m InJoonNeural -4% · 아이 대사(따옴표) SunHiNeural pitch +35Hz rate +2%)
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SHELF = "🌿 마음 동화"
TID = "invisible_root"

THEME = json.loads(r"""
{
 "id": "invisible_root",
 "creator": "뮤즈",
 "bgm": "bgm/bgm_invisible_root.mp3",
 "title": "보이지 않는 뿌리",
 "subtitle": "바람에 흔들려도 쓰러지지 않는 작은 나무 이야기",
 "accent": "#3d7a44",
 "shelf": "🌿 마음 동화",
 "preview": true,
 "cover": "themes/invisible_root/cover.jpg",
 "coverFocus": [
  50,
  45
 ],
 "endingImage": "themes/invisible_root/ending.jpg",
 "intro": [
  "바람이 세게 부는 날, 모자도 화분도 넘어갔어요.",
  "그런데 작은 나무만 흔들리며 서 있었지요. 왜일까요?"
 ],
 "ending": "보이지 않는 곳에서 나를 세우는 것들이 있어요. 오늘도 뿌리처럼 조용히 버텨 준 하루에게 고마워요.",
 "pages": [
  {
   "id": "invisible_root_p1",
   "title": "바람이 부는 언덕",
   "image": "themes/invisible_root/p1.jpg",
   "aspect": [
    2048,
    1152
   ],
   "story": [
    "큰 바람이 불어 모자가 날아갔어요. 옆집 화분도 넘어졌지요. 그런데 작은 나무 한 그루만 이리저리 흔들리면서도 쓰러지지 않았어요.",
    "“너는 왜 안 쓰러져?” 아이가 물었어요."
   ],
   "congrats": "다섯 가지를 다 찾았어요!",
   "items": [
    {
     "key": "hat",
     "name": "날아간 빨간 모자",
     "x": 17,
     "y": 16,
     "r": 6,
     "difficulty": "easy",
     "hint": "왼쪽 위 하늘, 바람에 빙글 도는 빨간 것을 찾아보세요.",
     "line": "날아간 빨간 모자예요. 바람이 데려가고 있어요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p1_hat.mp3",
      "m": "themes/invisible_root/audio/m/p1_hat.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p1_hat_hint.mp3",
      "m": "themes/invisible_root/audio/m/p1_hat_hint.mp3"
     }
    },
    {
     "key": "pot",
     "name": "넘어진 화분",
     "x": 71,
     "y": 81,
     "r": 6,
     "difficulty": "easy",
     "hint": "오른쪽 아래, 흙을 쏟으며 누워 있는 갈색 그릇을 찾아보세요.",
     "line": "넘어진 화분이에요. 바람에 쿵 넘어졌어요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p1_pot.mp3",
      "m": "themes/invisible_root/audio/m/p1_pot.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p1_pot_hint.mp3",
      "m": "themes/invisible_root/audio/m/p1_pot_hint.mp3"
     }
    },
    {
     "key": "tree",
     "name": "흔들리는 작은 나무",
     "x": 57,
     "y": 35,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "가운데, 잎이 한쪽으로 쏠려 흔들리는 것을 찾아보세요.",
     "line": "흔들리는 작은 나무예요. 그래도 서 있어요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p1_tree.mp3",
      "m": "themes/invisible_root/audio/m/p1_tree.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p1_tree_hint.mp3",
      "m": "themes/invisible_root/audio/m/p1_tree_hint.mp3"
     }
    },
    {
     "key": "pinwheel",
     "name": "바람개비",
     "x": 10,
     "y": 79,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "왼쪽 아래 풀숲, 색색 날개가 도는 것을 찾아보세요.",
     "line": "바람개비예요. 바람이 셀수록 빨리 돌아요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p1_pinwheel.mp3",
      "m": "themes/invisible_root/audio/m/p1_pinwheel.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p1_pinwheel_hint.mp3",
      "m": "themes/invisible_root/audio/m/p1_pinwheel_hint.mp3"
     }
    },
    {
     "key": "ladybug",
     "name": "무당벌레",
     "x": 93,
     "y": 68,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "오른쪽 위 풀숲, 빨간 등에 검은 점이 있는 작은 친구를 찾아보세요.",
     "line": "무당벌레예요. 풀잎을 꼭 붙잡고 있어요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p1_ladybug.mp3",
      "m": "themes/invisible_root/audio/m/p1_ladybug.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p1_ladybug_hint.mp3",
      "m": "themes/invisible_root/audio/m/p1_ladybug_hint.mp3"
     }
    }
   ],
   "audio": {
    "f": "themes/invisible_root/audio/f/p1.mp3",
    "m": "themes/invisible_root/audio/m/p1.mp3"
   },
   "congratsAudio": {
    "f": "themes/invisible_root/audio/f/p1_congrats.mp3",
    "m": "themes/invisible_root/audio/m/p1_congrats.mp3"
   }
  },
  {
   "id": "invisible_root_p2",
   "title": "흔들려도 서 있는 이유",
   "image": "themes/invisible_root/p2.jpg",
   "aspect": [
    2048,
    1152
   ],
   "story": [
    "나무는 대답 대신 가지를 흔들었어요. 아이는 나무 밑동을 살살 파 보았어요. 흙 아래로 가느다란 줄기들이 사방으로 뻗어 있었어요.",
    "“아, 아래에서 붙잡고 있었구나.”"
   ],
   "congrats": "다섯 가지를 다 찾았어요!",
   "items": [
    {
     "key": "shovel",
     "name": "작은 삽",
     "x": 40,
     "y": 79,
     "r": 6,
     "difficulty": "easy",
     "hint": "가운데 아래, 빨간 손잡이가 달린 도구를 찾아보세요.",
     "line": "작은 삽이에요. 흙을 살살 파는 데 써요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p2_shovel.mp3",
      "m": "themes/invisible_root/audio/m/p2_shovel.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p2_shovel_hint.mp3",
      "m": "themes/invisible_root/audio/m/p2_shovel_hint.mp3"
     }
    },
    {
     "key": "can",
     "name": "파란 물뿌리개",
     "x": 88,
     "y": 58,
     "r": 6,
     "difficulty": "easy",
     "hint": "오른쪽, 긴 주둥이가 달린 파란 통을 찾아보세요.",
     "line": "파란 물뿌리개예요. 나무에게 물을 줄 거예요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p2_can.mp3",
      "m": "themes/invisible_root/audio/m/p2_can.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p2_can_hint.mp3",
      "m": "themes/invisible_root/audio/m/p2_can_hint.mp3"
     }
    },
    {
     "key": "root",
     "name": "드러난 뿌리 한 가닥",
     "x": 55,
     "y": 79,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "나무 밑동 아래, 흙 밖으로 나온 가느다란 줄을 찾아보세요.",
     "line": "드러난 뿌리 한 가닥이에요. 땅을 붙잡고 있었어요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p2_root.mp3",
      "m": "themes/invisible_root/audio/m/p2_root.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p2_root_hint.mp3",
      "m": "themes/invisible_root/audio/m/p2_root_hint.mp3"
     }
    },
    {
     "key": "worm",
     "name": "지렁이",
     "x": 64,
     "y": 87,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 아래 흙 속, 분홍빛으로 굽은 친구를 찾아보세요.",
     "line": "지렁이예요. 흙 속을 천천히 지나가요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p2_worm.mp3",
      "m": "themes/invisible_root/audio/m/p2_worm.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p2_worm_hint.mp3",
      "m": "themes/invisible_root/audio/m/p2_worm_hint.mp3"
     }
    },
    {
     "key": "ant",
     "name": "개미",
     "x": 74,
     "y": 95,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "오른쪽 아래 돌 앞, 아주 작은 검은 친구를 찾아보세요.",
     "line": "개미예요. 돌 아래 집으로 가는 길이에요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p2_ant.mp3",
      "m": "themes/invisible_root/audio/m/p2_ant.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p2_ant_hint.mp3",
      "m": "themes/invisible_root/audio/m/p2_ant_hint.mp3"
     }
    }
   ],
   "audio": {
    "f": "themes/invisible_root/audio/f/p2.mp3",
    "m": "themes/invisible_root/audio/m/p2.mp3"
   },
   "congratsAudio": {
    "f": "themes/invisible_root/audio/f/p2_congrats.mp3",
    "m": "themes/invisible_root/audio/m/p2_congrats.mp3"
   }
  },
  {
   "id": "invisible_root_p3",
   "title": "보이지 않는 일",
   "image": "themes/invisible_root/p3.jpg",
   "aspect": [
    2048,
    1152
   ],
   "story": [
    "뿌리는 물을 마시고, 바람이 불면 땅을 꼭 붙잡아요. 아무도 보지 않는 곳에서 나무를 세우는 일을 매일 하고 있었어요.",
    "아이는 파낸 흙을 다시 덮어 주었어요. “이제 알겠어. 안 보여도 일하고 있었네.”"
   ],
   "congrats": "다섯 가지를 다 찾았어요!",
   "items": [
    {
     "key": "drop",
     "name": "물방울",
     "x": 17,
     "y": 18,
     "r": 6,
     "difficulty": "easy",
     "hint": "왼쪽 위 하늘, 맑고 둥근 한 방울을 찾아보세요.",
     "line": "물방울이에요. 뿌리가 마실 물이에요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p3_drop.mp3",
      "m": "themes/invisible_root/audio/m/p3_drop.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p3_drop_hint.mp3",
      "m": "themes/invisible_root/audio/m/p3_drop_hint.mp3"
     }
    },
    {
     "key": "sprout",
     "name": "새싹",
     "x": 86,
     "y": 39,
     "r": 6,
     "difficulty": "easy",
     "hint": "오른쪽, 잎 두 장을 활짝 편 작은 식물을 찾아보세요.",
     "line": "새싹이에요. 이제 막 자라나고 있어요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p3_sprout.mp3",
      "m": "themes/invisible_root/audio/m/p3_sprout.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p3_sprout_hint.mp3",
      "m": "themes/invisible_root/audio/m/p3_sprout_hint.mp3"
     }
    },
    {
     "key": "rootnet",
     "name": "흙 속 뿌리망",
     "x": 54,
     "y": 76,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "가운데 아래 흙 속, 사방으로 뻗은 가느다란 그물을 찾아보세요.",
     "line": "흙 속 뿌리망이에요. 나무를 꼭 세우고 있어요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p3_rootnet.mp3",
      "m": "themes/invisible_root/audio/m/p3_rootnet.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p3_rootnet_hint.mp3",
      "m": "themes/invisible_root/audio/m/p3_rootnet_hint.mp3"
     }
    },
    {
     "key": "stone",
     "name": "작은 돌",
     "x": 26,
     "y": 87,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "왼쪽 아래 흙 속, 회색빛 둥근 것을 찾아보세요.",
     "line": "작은 돌이에요. 흙 속에 조용히 묻혀 있어요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p3_stone.mp3",
      "m": "themes/invisible_root/audio/m/p3_stone.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p3_stone_hint.mp3",
      "m": "themes/invisible_root/audio/m/p3_stone_hint.mp3"
     }
    },
    {
     "key": "whitedot",
     "name": "뿌리 끝 흰 점",
     "x": 74,
     "y": 89,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "오른쪽 아래 뿌리 끝, 아주 작은 흰 점을 찾아보세요.",
     "line": "뿌리 끝 흰 점이에요. 새로 자라는 자리예요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p3_whitedot.mp3",
      "m": "themes/invisible_root/audio/m/p3_whitedot.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p3_whitedot_hint.mp3",
      "m": "themes/invisible_root/audio/m/p3_whitedot_hint.mp3"
     }
    }
   ],
   "audio": {
    "f": "themes/invisible_root/audio/f/p3.mp3",
    "m": "themes/invisible_root/audio/m/p3.mp3"
   },
   "congratsAudio": {
    "f": "themes/invisible_root/audio/f/p3_congrats.mp3",
    "m": "themes/invisible_root/audio/m/p3_congrats.mp3"
   }
  },
  {
   "id": "invisible_root_p4",
   "title": "다시 바람이 불어도",
   "image": "themes/invisible_root/p4.jpg",
   "aspect": [
    2048,
    1152
   ],
   "story": [
    "다음 날 또 바람이 불었어요. 모자는 또 날아갈 뻔했지만, 아이는 나무 옆에 서서 웃었어요.",
    "“흔들리는 건 약한 게 아니야. 아래가 튼튼하면 흔들려도 서 있을 수 있어.”"
   ],
   "congrats": "다섯 가지를 다 찾았어요!",
   "items": [
    {
     "key": "hat2",
     "name": "빨간 모자",
     "x": 49,
     "y": 63,
     "r": 6,
     "difficulty": "easy",
     "hint": "가운데, 아이 손에 꼭 잡힌 빨간 것을 찾아보세요.",
     "line": "빨간 모자예요. 오늘은 꼭 붙잡았어요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p4_hat2.mp3",
      "m": "themes/invisible_root/audio/m/p4_hat2.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p4_hat2_hint.mp3",
      "m": "themes/invisible_root/audio/m/p4_hat2_hint.mp3"
     }
    },
    {
     "key": "tree2",
     "name": "작은 나무",
     "x": 41,
     "y": 30,
     "r": 6,
     "difficulty": "easy",
     "hint": "가운데 위, 초록 잎이 바람에 흔들리는 것을 찾아보세요.",
     "line": "작은 나무예요. 흔들려도 서 있어요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p4_tree2.mp3",
      "m": "themes/invisible_root/audio/m/p4_tree2.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p4_tree2_hint.mp3",
      "m": "themes/invisible_root/audio/m/p4_tree2_hint.mp3"
     }
    },
    {
     "key": "bench",
     "name": "벤치",
     "x": 20.5,
     "y": 70.5,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "왼쪽 뒤 풀밭, 나무로 만든 긴 의자를 찾아보세요.",
     "line": "벤치예요. 바람을 맞으며 쉬는 자리예요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p4_bench.mp3",
      "m": "themes/invisible_root/audio/m/p4_bench.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p4_bench_hint.mp3",
      "m": "themes/invisible_root/audio/m/p4_bench_hint.mp3"
     }
    },
    {
     "key": "cloud",
     "name": "구름",
     "x": 85,
     "y": 14,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "오른쪽 위 하늘, 하얗고 폭신한 것을 찾아보세요.",
     "line": "구름이에요. 바람 따라 천천히 가요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p4_cloud.mp3",
      "m": "themes/invisible_root/audio/m/p4_cloud.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p4_cloud_hint.mp3",
      "m": "themes/invisible_root/audio/m/p4_cloud_hint.mp3"
     }
    },
    {
     "key": "bird",
     "name": "작은 새",
     "x": 55,
     "y": 22,
     "r": 3.5,
     "difficulty": "hard",
     "hint": "나무 잎 사이, 살짝 얼굴을 내민 작은 친구를 찾아보세요.",
     "line": "작은 새예요. 잎 뒤에서 바람을 피하고 있어요.",
     "audio": {
      "f": "themes/invisible_root/audio/f/p4_bird.mp3",
      "m": "themes/invisible_root/audio/m/p4_bird.mp3"
     },
     "hintAudio": {
      "f": "themes/invisible_root/audio/f/p4_bird_hint.mp3",
      "m": "themes/invisible_root/audio/m/p4_bird_hint.mp3"
     }
    }
   ],
   "audio": {
    "f": "themes/invisible_root/audio/f/p4.mp3",
    "m": "themes/invisible_root/audio/m/p4.mp3"
   },
   "congratsAudio": {
    "f": "themes/invisible_root/audio/f/p4_congrats.mp3",
    "m": "themes/invisible_root/audio/m/p4_congrats.mp3"
   }
  }
 ],
 "audioNote": "BGM: 오하 스타일 자체 합성(펠트 피아노·하프·윈드차임, 100% 창작 멜로디, 원곡 없음 — 60.000초, 모노 44.1kHz 96kbps, -15.0 LUFS, TP -1.4 dBFS, 도입 무음 0, 끝 1.5초 페이드, G장조 6/8 ♩.=72 36마디 A–B–A′–Coda 자연 루프). 성우: 해설 f SunHiNeural · m InJoonNeural(-4%), 아이 대사(따옴표 부분)는 SunHiNeural(pitch +35Hz, rate +2%)로 분리 합성.",
 "introAudio": {
  "f": "themes/invisible_root/audio/f/intro.mp3",
  "m": "themes/invisible_root/audio/m/intro.mp3"
 },
 "endingAudio": {
  "f": "themes/invisible_root/audio/f/ending.mp3",
  "m": "themes/invisible_root/audio/m/ending.mp3"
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
