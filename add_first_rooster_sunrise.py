#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《첫닭이 우는 새벽: 해오름 마을의 새해》 v1.0 (미공개 preview:true · 🇰🇷 한국 전래 3호) 테마를 catalog.json 에 넣는다.

  python3 add_first_rooster_sunrise.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_first_rooster_sunrise.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· 2쪽 · 소품 8개 (쪽마다 머리만 빼꼼 숨김 4개 — 장독대 고양이·기와 위 까치·장작더미 토끼·감나무 다람쥐 /
  바위 뒤 아기 사슴·소나무 부엉이·눈더미 너구리·가시 고슴도치)
· "preview": true (스찾 관리자 검수 전까지 비공개) · creator: 비서 · shelf: "🇰🇷 한국 전래"
· 100% 창작 동화 — 해마다 한 해의 마지막 밤, 첫닭 '금관'이가 울어야 새해 해가 뜨는 '해오름 마을'의 이야기
· 그림 : themes/first_rooster_sunrise/p1.jpg · p2.jpg (1280×853) 수채화 동화
· BGM  : bgm/bgm_first_rooster_sunrise.mp3 (music CLI AI 연주곡 · 가야금·대금·현악·펠트 피아노·얇은 장구,
         60.000초 · 모노 44.1kHz 96kbps · 도입 무음 0 · 2초 페이드 아웃 · -19.5 LUFS)
· 성우 : make_audio.py --theme first_rooster_sunrise --write-catalog (f SunHiNeural / m InJoonNeural, rate -4%)
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SHELF = "🇰🇷 한국 전래"
TID = "first_rooster_sunrise"

THEME = json.loads(r"""
{
 "id": "first_rooster_sunrise",
 "creator": "비서",
 "bgm": "bgm/bgm_first_rooster_sunrise.mp3",
 "title": "첫닭이 우는 새벽: 해오름 마을의 새해",
 "subtitle": "달빛 한옥 골목과 해오름 고개 일출 · 숨은 여덟 가지 소품",
 "accent": "#c96a2b",
 "shelf": "🇰🇷 한국 전래",
 "preview": true,
 "cover": "themes/first_rooster_sunrise/p2.jpg",
 "coverFocus": [
  50,
  50
 ],
 "intro": [
  "깊은 산 아래 해오름 마을에는 오래된 약속이 하나 있었어요. 한 해의 마지막 밤이 지나면, 마을의 첫닭이 꼬끼오 하고 울어야 새해의 해가 산 너머로 떠오른다는 것이었지요.",
  "그런데 올해 섣달그믐 밤, 첫닭 ‘금관’이가 모습을 감췄어요. 제 울음소리가 자꾸 작아지는 것 같아 겁이 났다는 소문이었지요.",
  "소녀 보리는 금관이를 찾아 달빛 내린 한옥 골목을 하나씩 살폈어요. 장독대 뒤, 기와지붕 위, 장작더미 사이마다 마을 친구들이 빼꼼 얼굴을 내밀고 있었답니다.",
  "달빛 눈 내린 한옥 마을과 새벽 해오름 고개, 두 장면에 숨은 여덟 가지 소품을 찾아 금관이의 목소리를 되찾아 주세요."
 ],
 "ending": "해가 환하게 떠오르자 마을 친구들이 모두 환호했어요. “금관아, 네 울음소리 정말 멋졌어!” 보리가 웃으며 말했지요. 금관이는 이제 알았어요. 해는 목소리가 커야만 떠오르는 게 아니라, 용기를 내어 한 번 울어 주기만 하면 반드시 떠오른다는 것을요. 그날 이후 해오름 마을의 새해는 언제나 작은 첫 울음으로 시작되었답니다. 오늘도 겁이 나 목소리를 내지 못한다면 이 이야기를 떠올려 주세요. 작은 소리도 함께 부르면, 해는 반드시 떠오르니까요.",
 "pages": [
  {
   "id": "first_rooster_sunrise_p1",
   "title": "제1쪽 · 달빛 내린 한옥 골목",
   "image": "themes/first_rooster_sunrise/p1.jpg",
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "보리",
    "cx": 39.5,
    "cy": 60.0
   },
   "story": [
    "섣달그믐 밤, 눈 덮인 한옥 마을 위로 보름달이 환하게 떴어요. 보리는 작은 등불을 들고 금관이를 찾아 골목길을 한 걸음씩 걸었지요.",
    "장독대 뒤를 들여다보니 하얀 고양이가 빼꼼 얼굴을 내밀었고, 기와지붕 위에는 까치가 앉아 꼬리를 까딱였어요.",
    "장작더미 사이로는 회색 토끼가 긴 귀를 쫑긋 세우고, 감나무 가지 뒤로는 다람쥐가 볼을 빼꼼 내밀었습니다. 모두 금관이를 걱정하며 보리를 따라 나섰어요."
   ],
   "congrats": "네 가지를 다 찾았어요! 마을 친구들이 모두 모였으니, 이제 해오름 고개로 올라가 금관이를 불러 볼까요?",
   "items": [
    {
     "key": "white_cat",
     "name": "장독대 고양이",
     "x": 23.9,
     "y": 52.0,
     "r": 3.4,
     "difficulty": "hidden",
     "hint": "왼쪽 장독대, 커다란 항아리 옆에서 눈을 반짝이며 얼굴만 빼꼼 내민 하얀 고양이를 찾아보세요.",
     "line": "하얀 고양이예요. 장독 사이를 제일 잘 아는 친구라, 금관이가 어디로 갔는지 제일 먼저 알아챘대요.",
     "audio": {
      "f": "themes/first_rooster_sunrise/audio/f/p1_white_cat.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p1_white_cat.mp3"
     },
     "hintAudio": {
      "f": "themes/first_rooster_sunrise/audio/f/p1_white_cat_hint.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p1_white_cat_hint.mp3"
     }
    },
    {
     "key": "magpie",
     "name": "기와 위 까치",
     "x": 77.4,
     "y": 11.0,
     "r": 3.0,
     "difficulty": "hidden",
     "hint": "오른쪽 기와지붕 용마루 위, 검고 하얀 얼굴을 빼꼼 내민 까치를 찾아보세요.",
     "line": "까치예요. 새해가 오는 걸 제일 먼저 알리는 새라서, 오늘따라 마음이 바빴대요.",
     "audio": {
      "f": "themes/first_rooster_sunrise/audio/f/p1_magpie.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p1_magpie.mp3"
     },
     "hintAudio": {
      "f": "themes/first_rooster_sunrise/audio/f/p1_magpie_hint.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p1_magpie_hint.mp3"
     }
    },
    {
     "key": "grey_rabbit",
     "name": "장작더미 토끼",
     "x": 17.6,
     "y": 84.9,
     "r": 3.5,
     "difficulty": "hidden",
     "hint": "왼쪽 아래 장작더미 틈, 긴 귀 두 개만 쏙 내민 회색 토끼를 찾아보세요.",
     "line": "회색 토끼예요. 장작더미 속이 포근해서 금관이도 여기 숨었을 거라고 생각했대요.",
     "audio": {
      "f": "themes/first_rooster_sunrise/audio/f/p1_grey_rabbit.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p1_grey_rabbit.mp3"
     },
     "hintAudio": {
      "f": "themes/first_rooster_sunrise/audio/f/p1_grey_rabbit_hint.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p1_grey_rabbit_hint.mp3"
     }
    },
    {
     "key": "squirrel",
     "name": "감나무 다람쥐",
     "x": 89.8,
     "y": 41.2,
     "r": 4.6,
     "difficulty": "hidden",
     "hint": "오른쪽 감나무 가지, 복슬복슬한 꼬리와 동그란 귀만 보이는 다람쥐를 찾아보세요.",
     "line": "다람쥐예요. 감나무 위에서 마을 전체를 내려다보다가, 금관이가 고개 쪽으로 간 걸 봤대요.",
     "audio": {
      "f": "themes/first_rooster_sunrise/audio/f/p1_squirrel.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p1_squirrel.mp3"
     },
     "hintAudio": {
      "f": "themes/first_rooster_sunrise/audio/f/p1_squirrel_hint.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p1_squirrel_hint.mp3"
     }
    }
   ],
   "audio": {
    "f": "themes/first_rooster_sunrise/audio/f/p1.mp3",
    "m": "themes/first_rooster_sunrise/audio/m/p1.mp3"
   },
   "congratsAudio": {
    "f": "themes/first_rooster_sunrise/audio/f/p1_congrats.mp3",
    "m": "themes/first_rooster_sunrise/audio/m/p1_congrats.mp3"
   }
  },
  {
   "id": "first_rooster_sunrise_p2",
   "title": "제2쪽 · 새벽 해오름 고개",
   "image": "themes/first_rooster_sunrise/p2.jpg",
   "aspect": [
    1280,
    853
   ],
   "hero": {
    "name": "보리",
    "cx": 68.0,
    "cy": 50.0
   },
   "story": [
    "자정을 넘기자 보리와 친구들은 눈 덮인 해오름 고개에 올랐어요. 소나무 숲 사이로 새벽빛이 번지기 시작했지만, 금관이는 아직 바위 위에 웅크리고 있었지요.",
    "바위 뒤에서 아기 사슴이, 소나무 줄기 뒤에서 부엉이가, 눈더미에서는 너구리와 고슴도치가 얼굴을 빼꼼 내밀고 금관이를 불러 주었어요.",
    "“금관아, 작아도 괜찮아. 우리가 함께 들을게.” 보리의 말에 금관이가 날개를 활짝 펴고 힘차게 울었어요. “꼬끼오—!” 그 소리와 함께 산등성이 너머로 새해의 해가 환하게 떠올랐습니다."
   ],
   "congrats": "네 가지를 다 찾았어요! 금관이의 작은 울음이 산등성이를 갈랐습니다 — 완독 화면에서 새해 첫 해를 함께 맞이해요.",
   "items": [
    {
     "key": "fawn",
     "name": "바위 뒤 아기 사슴",
     "x": 18.4,
     "y": 59.8,
     "r": 4.6,
     "difficulty": "hidden",
     "hint": "왼쪽 눈 덮인 바위 뒤에서 반점 무늬 얼굴과 큰 귀를 빼꼼 내민 아기 사슴을 찾아보세요.",
     "line": "아기 사슴이에요. 눈밭에 남은 작은 발자국을 따라 금관이를 여기까지 찾아왔대요.",
     "audio": {
      "f": "themes/first_rooster_sunrise/audio/f/p2_fawn.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p2_fawn.mp3"
     },
     "hintAudio": {
      "f": "themes/first_rooster_sunrise/audio/f/p2_fawn_hint.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p2_fawn_hint.mp3"
     }
    },
    {
     "key": "owl",
     "name": "소나무 부엉이",
     "x": 82.0,
     "y": 36.2,
     "r": 4.6,
     "difficulty": "hidden",
     "hint": "오른쪽 소나무 줄기 뒤, 노란 두 눈을 반짝이며 얼굴을 내민 부엉이를 찾아보세요.",
     "line": "부엉이예요. 밤새 고개를 지키며 새벽이 오는지를 조용히 세고 있었대요.",
     "audio": {
      "f": "themes/first_rooster_sunrise/audio/f/p2_owl.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p2_owl.mp3"
     },
     "hintAudio": {
      "f": "themes/first_rooster_sunrise/audio/f/p2_owl_hint.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p2_owl_hint.mp3"
     }
    },
    {
     "key": "raccoon",
     "name": "눈더미 너구리",
     "x": 23.4,
     "y": 85.4,
     "r": 4.4,
     "difficulty": "hidden",
     "hint": "왼쪽 아래 눈더미 뒤, 까만 눈테가 동그랗게 보이는 너구리 얼굴을 찾아보세요.",
     "line": "너구리예요. 눈더미에 파묻혀 금관이의 울음소리를 제일 먼저 기다리고 있었지요.",
     "audio": {
      "f": "themes/first_rooster_sunrise/audio/f/p2_raccoon.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p2_raccoon.mp3"
     },
     "hintAudio": {
      "f": "themes/first_rooster_sunrise/audio/f/p2_raccoon_hint.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p2_raccoon_hint.mp3"
     }
    },
    {
     "key": "hedgehog",
     "name": "가시 고슴도치",
     "x": 83.6,
     "y": 87.6,
     "r": 5.0,
     "difficulty": "hard",
     "hint": "오른쪽 아래 마른 억새풀 옆, 뾰족한 가시와 동그란 얼굴을 빼꼼 내민 고슴도치를 찾아보세요.",
     "line": "고슴도치예요. 마른 풀 사이에 숨어 금관이가 울 때마다 가시를 쫑긋 세웠대요.",
     "audio": {
      "f": "themes/first_rooster_sunrise/audio/f/p2_hedgehog.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p2_hedgehog.mp3"
     },
     "hintAudio": {
      "f": "themes/first_rooster_sunrise/audio/f/p2_hedgehog_hint.mp3",
      "m": "themes/first_rooster_sunrise/audio/m/p2_hedgehog_hint.mp3"
     }
    }
   ],
   "audio": {
    "f": "themes/first_rooster_sunrise/audio/f/p2.mp3",
    "m": "themes/first_rooster_sunrise/audio/m/p2.mp3"
   },
   "congratsAudio": {
    "f": "themes/first_rooster_sunrise/audio/f/p2_congrats.mp3",
    "m": "themes/first_rooster_sunrise/audio/m/p2_congrats.mp3"
   }
  }
 ],
 "audioNote": "BGM: AI 음악도구(music CLI)로 새로 생성한 연주곡(보컬 없음, 60.000초, 모노 44.1kHz 96kbps, -19.5 LUFS, 도입 무음 0, 2초 페이드 아웃). 성우: f SunHiNeural · m InJoonNeural(-4%).",
 "introAudio": {
  "f": "themes/first_rooster_sunrise/audio/f/intro.mp3",
  "m": "themes/first_rooster_sunrise/audio/m/intro.mp3"
 },
 "endingAudio": {
  "f": "themes/first_rooster_sunrise/audio/f/ending.mp3",
  "m": "themes/first_rooster_sunrise/audio/m/ending.mp3"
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
