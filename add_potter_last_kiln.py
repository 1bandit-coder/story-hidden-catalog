#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《0.1mm의 그릇: 도공의 마지막 가마》 v1.0 (미공개 preview:true) 내면동화 테마를 catalog.json 에 넣는다.

  python3 add_potter_last_kiln.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_potter_last_kiln.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· 2쪽 · 소품 8개 (쪽마다 빼꼼 숨김 4개 — 파랑새·부엉이·달빛 고양이·금빛 붓 / 까치·초록 개구리·하얀 토끼·하얀 강아지)
· "preview": true (스찾 관리자 검수 전까지 비공개)
· shelf: "🌙 내면동화"
· 그림 : themes/potter_last_kiln/p1.jpg · p2.jpg (1280×853) 수채화 동화
· BGM  : bgm/bgm_potter_last_kiln.mp3 (music CLI AI 연주곡 — 펠트 피아노·스트링·대금·첼로,
         60.000초 · 모노 44.1kHz 96kbps · 도입 무음 0 · 2초 페이드 인/아웃 · -19.5 LUFS)
· 성우 : make_audio.py --theme potter_last_kiln --write-catalog (f SunHiNeural / m InJoonNeural, rate -4%)
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
SHELF = "🌙 내면동화"
TID = "potter_last_kiln"

THEME = json.loads(r"""
{
 "id": "potter_last_kiln",
 "creator": "비서",
 "bgm": "bgm/bgm_potter_last_kiln.mp3",
 "title": "0.1mm의 그릇: 도공의 마지막 가마",
 "subtitle": "0.1밀리미터가 남긴 빛 · 달빛 도요지와 새벽 가마의 두 장면",
 "accent": "#9a6a3e",
 "shelf": "🌙 내면동화",
 "preview": true,
 "cover": "themes/potter_last_kiln/p2.jpg",
 "coverFocus": [50, 55],
 "intro": [
  "깊은 산자락 도요지, 밤이 오면 도공 한결의 물레가 조용히 돌기 시작했어요.",
  "한결은 반듯한 그릇을 빚었지만, 0.1밀리미터만 어긋나도 스스로 그릇을 깨뜨렸지요.",
  "마지막 가마에 남은 것은 금이 간 흰 대접 하나. 작은 제자 솔이가 그 조각을 들고 말했어요. “선생님, 여기 빛이 새어 나와요.”",
  "달빛 도요지의 밤과 새벽 첫 불의 가마, 두 장면에 숨은 여덟 가지 소품을 찾아 한결의 마지막 가마를 함께 열어 보세요."
 ],
 "ending": "새벽 햇살이 가마의 입을 비추자, 금이 간 흰 대접은 실금마다 금빛으로 반짝였습니다. 한결은 그릇의 굽을 다시 재 보았지요. “0.1밀리미터가 비뚤어졌네.” 그런데 이번에는 깨뜨리지 않았습니다. 솔이가 빛나는 금을 손가락으로 짚으며 말했어요. “선생님, 이 자리에서 빛이 나요. 갈라졌기 때문에 더 빛나는 거예요.” 한결은 오랜만에 소리 내어 웃었습니다. 완벽하지 않아도, 금이 간 자리까지 안고 태어난 그릇은 그날 가마에서 가장 환하게 빛났답니다. 오늘도 마음에 0.1밀리미터의 흠이 보인다면, 그 자리에도 빛이 새어 들고 있다는 걸 기억해 주세요.",
 "pages": [
  {
   "id": "potter_last_kiln_p1",
   "title": "제1쪽 · 0.1밀리미터의 밤",
   "image": "themes/potter_last_kiln/p1.jpg",
   "aspect": [1280, 853],
   "hero": {
    "name": "도공 한결",
    "cx": 43.0,
    "cy": 50.0
   },
   "story": [
    "밤바람이 기와를 스칠 때마다 도요지의 등잔이 흔들렸어요. 한결은 식은 흙을 다시 물에 풀어 오늘 열한 번째 대접을 물레 위에 올렸지요.",
    "손끝에 감각이 살아나자 그릇은 숨을 쉬듯 둥글어졌어요. 그런데 자를 대 보니 굽이 딱 0.1밀리미터 비뚤어져 있었습니다. 한결은 한숨을 쉬고 대접을 조용히 내려놓았지요.",
    "문간의 옹기 항아리 뒤로 고양이 한 마리가 빼꼼 얼굴을 내밀었어요. 마당 끝, 작은 가마에는 아직 불씨가 숨 쉬고 있었습니다."
   ],
   "congrats": "네 가지를 다 찾았어요! 달빛 도요지의 밤을 다 밝혔으니, 이제 마지막 가마의 새벽으로 넘어가 볼까요?",
   "items": [
    {
     "key": "blue_bird",
     "name": "파랑새",
     "x": 36.5,
     "y": 25.4,
     "r": 4.2,
     "difficulty": "hidden",
     "hint": "왼쪽 위 선반, 흰 접시 옆에서 파란 얼굴을 빼꼼 내민 친구를 찾아보세요.",
     "line": "파랑새예요. 매일 밤 선반 위에서 한결의 물레가 도는지 조용히 지켜보는 친구랍니다.",
     "audio": {
      "f": "themes/potter_last_kiln/audio/f/p1_blue_bird.mp3",
      "m": "themes/potter_last_kiln/audio/m/p1_blue_bird.mp3"
     },
     "hintAudio": {
      "f": "themes/potter_last_kiln/audio/f/p1_blue_bird_hint.mp3",
      "m": "themes/potter_last_kiln/audio/m/p1_blue_bird_hint.mp3"
     }
    },
    {
     "key": "owl",
     "name": "부엉이",
     "x": 75.3,
     "y": 16.4,
     "r": 3.5,
     "difficulty": "hidden",
     "hint": "오른쪽 위 서까래 사이, 노란 두 눈이 반짝이는 둥근 얼굴을 찾아보세요.",
     "line": "부엉이예요. 밤이 깊으면 서까래에서 한결의 한숨을 조용히 세는 친구지요.",
     "audio": {
      "f": "themes/potter_last_kiln/audio/f/p1_owl.mp3",
      "m": "themes/potter_last_kiln/audio/m/p1_owl.mp3"
     },
     "hintAudio": {
      "f": "themes/potter_last_kiln/audio/f/p1_owl_hint.mp3",
      "m": "themes/potter_last_kiln/audio/m/p1_owl_hint.mp3"
     }
    },
    {
     "key": "moon_cat",
     "name": "달빛 고양이",
     "x": 21.4,
     "y": 65.2,
     "r": 4.5,
     "difficulty": "hidden",
     "hint": "왼쪽 문간, 커다란 옹기 항아리 뒤에서 얼굴을 내민 주황빛 고양이를 찾아보세요.",
     "line": "달빛 고양이예요. 그릇 조각이 떨어질 때마다 항아리 뒤에서 슬그머니 얼굴을 내밀어요.",
     "audio": {
      "f": "themes/potter_last_kiln/audio/f/p1_moon_cat.mp3",
      "m": "themes/potter_last_kiln/audio/m/p1_moon_cat.mp3"
     },
     "hintAudio": {
      "f": "themes/potter_last_kiln/audio/f/p1_moon_cat_hint.mp3",
      "m": "themes/potter_last_kiln/audio/m/p1_moon_cat_hint.mp3"
     }
    },
    {
     "key": "gold_brush",
     "name": "금빛 붓",
     "x": 93.1,
     "y": 51.6,
     "r": 3.2,
     "difficulty": "hard",
     "hint": "오른쪽 작업대, 청록 붓꽂이에서 금빛 끝을 빼꼼 내민 붓을 찾아보세요. 딱 하나뿐이에요.",
     "line": "금빛 붓이에요. 갈라진 그릇의 금을 이어 줄 때만 한결이 꺼내는 소중한 붓이지요.",
     "audio": {
      "f": "themes/potter_last_kiln/audio/f/p1_gold_brush.mp3",
      "m": "themes/potter_last_kiln/audio/m/p1_gold_brush.mp3"
     },
     "hintAudio": {
      "f": "themes/potter_last_kiln/audio/f/p1_gold_brush_hint.mp3",
      "m": "themes/potter_last_kiln/audio/m/p1_gold_brush_hint.mp3"
     }
    }
   ],
   "audio": {
    "f": "themes/potter_last_kiln/audio/f/p1.mp3",
    "m": "themes/potter_last_kiln/audio/m/p1.mp3"
   },
   "congratsAudio": {
    "f": "themes/potter_last_kiln/audio/f/p1_congrats.mp3",
    "m": "themes/potter_last_kiln/audio/m/p1_congrats.mp3"
   }
  },
  {
   "id": "potter_last_kiln_p2",
   "title": "제2쪽 · 마지막 가마의 새벽",
   "image": "themes/potter_last_kiln/p2.jpg",
   "aspect": [1280, 853],
   "hero": {
    "name": "도공 한결",
    "cx": 45.5,
    "cy": 52.0
   },
   "story": [
    "새벽이 오자 한결은 마지막 가마에 넣을 흰 대접을 꺼냈어요. 어제 끝내 깨뜨리지 못한, 금이 간 대접이었지요. 솔이가 산에서 캐 온 금빛 흙을 개어 갈라진 금 사이로 한 땀 한 땀 발라 주었습니다.",
    "가마에 불이 붙고 해가 산등성이를 넘을 무렵, 마침내 가마의 입이 열렸어요. 아침 햇살이 스치자 금이 간 자리가 오히려 가장 환하게 빛났습니다.",
    "“0.1밀리미터도 못 맞춘 그릇인데.” 한결이 중얼거리자 솔이가 꽃처럼 웃었어요. “그래도 선생님, 이건 제일 빛나는 그릇이에요!”"
   ],
   "congrats": "네 가지를 다 찾았어요! 마지막 가마가 활짝 열렸습니다 — 완독 화면에서 한결의 마지막 한마디를 들어 보세요.",
   "items": [
    {
     "key": "magpie",
     "name": "까치",
     "x": 18.8,
     "y": 32.8,
     "r": 4.0,
     "difficulty": "hidden",
     "hint": "왼쪽 위 담장 기와 너머, 검고 하얀 얼굴을 빼꼼 내민 새를 찾아보세요.",
     "line": "까치예요. 새벽마다 담장 위에 앉아 오늘은 좋은 그릇이 나올 거라고 일러 주는 친구지요.",
     "audio": {
      "f": "themes/potter_last_kiln/audio/f/p2_magpie.mp3",
      "m": "themes/potter_last_kiln/audio/m/p2_magpie.mp3"
     },
     "hintAudio": {
      "f": "themes/potter_last_kiln/audio/f/p2_magpie_hint.mp3",
      "m": "themes/potter_last_kiln/audio/m/p2_magpie_hint.mp3"
     }
    },
    {
     "key": "green_frog",
     "name": "초록 개구리",
     "x": 10.9,
     "y": 54.3,
     "r": 3.8,
     "difficulty": "hidden",
     "hint": "왼쪽 아래 커다란 물항아리 아가리 위로 얼굴을 내민 초록 친구를 찾아보세요.",
     "line": "초록 개구리예요. 가마에 불을 지피기 전, 물항아리에서 얼굴을 내밀어 불씨를 걱정해요.",
     "audio": {
      "f": "themes/potter_last_kiln/audio/f/p2_green_frog.mp3",
      "m": "themes/potter_last_kiln/audio/m/p2_green_frog.mp3"
     },
     "hintAudio": {
      "f": "themes/potter_last_kiln/audio/f/p2_green_frog_hint.mp3",
      "m": "themes/potter_last_kiln/audio/m/p2_green_frog_hint.mp3"
     }
    },
    {
     "key": "white_rabbit",
     "name": "하얀 토끼",
     "x": 83.9,
     "y": 64.2,
     "r": 4.0,
     "difficulty": "hidden",
     "hint": "오른쪽 가마 옆 항아리들 사이, 귀를 쫑긋 세운 하얀 얼굴을 찾아보세요.",
     "line": "하얀 토끼예요. 가마 옆 항아리 뒤에 숨어 금이 간 대접이 어떻게 나올지 궁금해해요.",
     "audio": {
      "f": "themes/potter_last_kiln/audio/f/p2_white_rabbit.mp3",
      "m": "themes/potter_last_kiln/audio/m/p2_white_rabbit.mp3"
     },
     "hintAudio": {
      "f": "themes/potter_last_kiln/audio/f/p2_white_rabbit_hint.mp3",
      "m": "themes/potter_last_kiln/audio/m/p2_white_rabbit_hint.mp3"
     }
    },
    {
     "key": "white_puppy",
     "name": "하얀 강아지",
     "x": 75.0,
     "y": 88.5,
     "r": 5.0,
     "difficulty": "hidden",
     "hint": "오른쪽 아래 장작더미 뒤에서 앞발을 내민 하얀 강아지를 찾아보세요.",
     "line": "하얀 강아지예요. 마을에서 가장 먼저 달려와 가마 문이 열리기를 장작더미 뒤에서 기다렸어요.",
     "audio": {
      "f": "themes/potter_last_kiln/audio/f/p2_white_puppy.mp3",
      "m": "themes/potter_last_kiln/audio/m/p2_white_puppy.mp3"
     },
     "hintAudio": {
      "f": "themes/potter_last_kiln/audio/f/p2_white_puppy_hint.mp3",
      "m": "themes/potter_last_kiln/audio/m/p2_white_puppy_hint.mp3"
     }
    }
   ],
   "audio": {
    "f": "themes/potter_last_kiln/audio/f/p2.mp3",
    "m": "themes/potter_last_kiln/audio/m/p2.mp3"
   },
   "congratsAudio": {
    "f": "themes/potter_last_kiln/audio/f/p2_congrats.mp3",
    "m": "themes/potter_last_kiln/audio/m/p2_congrats.mp3"
   }
  }
 ],
 "audioNote": "BGM: AI 음악도구(music CLI)로 새로 생성한 연주곡(보컬 없음, 60.000초, 모노 44.1kHz 96kbps, -19.5 LUFS, 도입 무음 0, 2초 페이드 인/아웃). 성우: f SunHiNeural · m InJoonNeural(-4%).",
 "introAudio": {
  "f": "themes/potter_last_kiln/audio/f/intro.mp3",
  "m": "themes/potter_last_kiln/audio/m/intro.mp3"
 },
 "endingAudio": {
  "f": "themes/potter_last_kiln/audio/f/ending.mp3",
  "m": "themes/potter_last_kiln/audio/m/ending.mp3"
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
