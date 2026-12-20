#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🎵 동요 책장 2호 《산토끼: 달빛 숲속 도토리 소풍》 미공개(preview) 테마를 catalog.json 에 넣는다.

  python3 add_mountain_rabbit.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_mountain_rabbit.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· [헌법] 캐구 — 100% 오리지널 창작 캐릭터·구도·소품
· "preview": true (관리자 기기에서만 보이는 가편)
· shelf: "🎵 동요" (2호) — shelves 목록에서 "🇰🇷 한국 전래" 바로 앞에 배치
· 그림 : themes/mountain_rabbit/p1.jpg (푸른 옹달샘과 이끼 바위 숲길)
         themes/mountain_rabbit/p2.jpg (노을 언덕 위 도토리 소풍 잔치)
· BGM  : bgm/bgm_mountain_rabbit.mp3 (60초·모노·96kbps·-19.5 LUFS)
· 성우 음원은 add 후 `python3 make_audio.py --theme mountain_rabbit --write-catalog`
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"

SHELF = "🎵 동요"
AFTER = "🇰🇷 한국 전래"
TID = "mountain_rabbit"


def item(key, name, x, y, r, hint, line):
    return {"key": key, "name": name, "x": x, "y": y, "r": r, "hint": hint, "line": line}


THEME = {
    "id": TID,
    "bgm": "bgm/bgm_%s.mp3" % TID,
    "title": "산토끼: 달빛 숲속 도토리 소풍",
    "subtitle": "푸른 옹달샘 숲길 · 노을 언덕 도토리 소풍에 숨은 여덟 가지 소품",
    "accent": "#8a4a2a",
    "shelf": SHELF,
    "preview": True,
    "cover": "themes/%s/p1.jpg" % TID,
    "coverFocus": [50, 50],
    "intro": [
        "산토끼 토끼야, 어디를 가느냐. 깡충깡충 뛰는 엄마 토끼와 아기 토끼 셋이 아침 숲길을 나섰습니다. 빨간 스카프를 두른 엄마 토끼가 맨 앞에서 깡충 셉니다.",
        "옹달샘을 건너 노을 언덕에 다다르니, 커다란 참나무 아래에 도토리 소풍 잔치가 벌어졌어요. 다람쥐 친구들도 산딸기와 도토리 빵을 들고 모여들었습니다.",
        "쿵! 깡충. 한 번 뛰어 푸른 옹달샘 징검다리를 건너고, 한 번 뛰어 노을 언덕 도토리 소풍으로 떠나요. 두 장면에 숨은 여덟 가지 소품을 찾아 주세요.",
        "소품을 하나 찾을 때마다 동요 한 소절이 따뜻하게 울려 퍼집니다.",
    ],
    "ending": "노을이 산 너머로 지고, 동그란 보름달이 숲속을 은은하게 비춥니다. 도토리 소풍 잔치는 달빛 소풍 잔치로 이어졌어요. 나무 피리를 부는 다람쥐 할아버지의 노래에 맞춰 토끼 가족과 다람쥐 친구들이 손에 손을 잡고 빙글빙글 돌았습니다. '산토끼 토끼야, 어디를 가느냐!' 노랫소리는 달빛을 타고 숲속 깊이 퍼져 나갔어요. 엄마 토끼는 도토리 등불을 들고 아기 토끼들의 집으로 돌아가는 길을 밝혔습니다. 오늘 밤에도 달빛 숲속에서는 귀를 쫑긋 세우면 산토끼들의 깡충깡충 발소리와 노랫소리가 들린답니다.",
    "pages": [
        {
            "id": TID + "_p1",
            "title": "제1쪽 · 푸른 옹달샘 징검다리",
            "image": "themes/%s/p1.jpg" % TID,
            "aspect": [1280, 853],
            "hero": {"name": "엄마 토끼", "cx": 42, "cy": 55},
            "story": [
                "해가 막 떠오른 아침, 이끼 바위가 둘러선 숲속 옹달샘에 맑은 물이 반짝입니다. 빨간 스카프를 두른 엄마 토끼가 아기 토끼 셋을 데리고 징검다리 앞에 섰어요.",
                "엄마 토끼는 '하나, 둘, 셋!' 하고 신나게 깡충 뛰어 징검다리를 건넙니다. 아기 토끼들은 엄마의 빨간 스카프만 바라보며 뒤따라 깡충깡충 뛰어요.",
                "옹달샘 물가 이끼 바위 위에는 초록 개구리가 앉아 낮잠을 자고 있고, 숲길 한쪽에는 노란 우산버섯이 우산을 활짝 펼쳤습니다. 나뭇가지에는 도토리 등불이 매달려 있고, 맑은 물 위에는 나뭇잎 배가 둥실 떠 있지요.",
                "도토리 등불, 이끼 개구리, 노란 우산버섯, 나뭇잎 배 — 네 가지 소품을 모두 찾아 주세요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았어요! 도토리 등불이 환하게 빛나자, 이끼 개구리가 '개굴개굴' 노래를 불렀어요. 나뭇잎 배가 물결을 타고 앞장서고, 우산버섯이 길을 가리키자 아기 토끼들이 '우리도 건널래요!' 하고 더 신나게 깡충깡충 뛰었답니다.",
            "items": [
                item(
                    "acorn_lantern", "도토리 등불", 31.6, 32.3, 2.6,
                    "왼쪽 위 굵은 나뭇가지에 줄로 매달린, 은은한 노란빛을 내는 도토리 모양 등불을 찾아보세요.",
                    "도토리 등불이에요! 이 등불은 숲길이 어두워지면 토끼 가족의 발밑을 환하게 비춰 준답니다.",
                ),
                item(
                    "moss_frog", "이끼 개구리", 28.1, 59.8, 3.4,
                    "개울 왼쪽 이끼 낀 바위 위, 초록빛 몸으로 물가를 바라보고 앉은 개구리를 찾아보세요.",
                    "이끼 개구리는 옹달샘의 안내자예요. 새벽마다 '개굴개굴' 노래하며 토끼 가족을 깨운답니다.",
                ),
                item(
                    "umbrella_mushroom", "노란 우산버섯", 62.4, 48.6, 5.6,
                    "징검다리 오른쪽 숲길, 하얀 점박이가 박힌 노란 우산 모양 버섯을 찾아보세요.",
                    "노란 우산버섯은 비가 오면 토끼 가족의 작은 우산이 되어 준대요. 오늘 아침에도 활짝 펼쳐져 있네요!",
                ),
                item(
                    "leaf_boat", "나뭇잎 배", 68.1, 76.5, 4.2,
                    "옹달샘 오른쪽 아래, 파란 물결 위에 둥실 떠 있는 초록 나뭇잎 배를 찾아보세요.",
                    "나뭇잎 배는 옹달샘 물결을 따라 노을 언덕까지 흘러가는 작은 배랍니다.",
                ),
            ],
        },
        {
            "id": TID + "_p2",
            "title": "제2쪽 · 노을 언덕 도토리 소풍",
            "image": "themes/%s/p2.jpg" % TID,
            "aspect": [1280, 853],
            "hero": {"name": "엄마 토끼", "cx": 44, "cy": 54},
            "story": [
                "해가 산등성이로 넘어가며 하늘을 붉게 물들입니다. 넓은 노을 언덕 위, 커다란 참나무가 주홍빛 단풍잎을 반짝이며 토끼 가족과 다람쥐 친구들을 불러 모았어요.",
                "나무 아래에는 빨간 체크무늬 돗자리가 펼쳐지고, 엄마 토끼가 빨간 주전자로 따뜻한 보리차를 따릅니다. 접시에는 도토리 빵이 수북하고, 그릇에는 산딸기가 가득 담겼어요.",
                "참나무 가지에는 도토리 등불이 노을빛처럼 환하게 빛나고, 돗자리 한쪽에는 도토리 빵 바구니와 산딸기 잼 단지, 나무 피리가 놓여 있습니다.",
                "도토리 등불, 도토리 빵 바구니, 산딸기 잼 단지, 나무 피리 — 네 가지 소품을 모두 찾아 주세요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았어요! 엄마 토끼가 도토리 빵 바구니를 열자 고소한 냄새가 언덕 가득 퍼졌어요. 산딸기 잼 단지를 돌려 바르고, 나무 피리를 불자 토끼와 다람쥐 모두 동요를 부르며 빙글빙글 춤을 췄답니다.",
            "items": [
                item(
                    "acorn_lantern", "도토리 등불", 47.0, 36.7, 3.2,
                    "커다란 참나무 가지에 매달려 노을빛처럼 환하게 빛나는 도토리 모양 등불을 찾아보세요.",
                    "노을이 질 때면 참나무에 매달린 도토리 등불이 켜져요. 멀리서도 토끼들의 소풍 자리를 환하게 알려 준답니다.",
                ),
                item(
                    "acorn_basket", "도토리 빵 바구니", 29.5, 68.0, 7.5,
                    "참나무 아래 돗자리 왼쪽, 뚜껑이 활짝 열린 바구니에 가득 담긴 도토리 빵을 찾아보세요.",
                    "도토리 빵은 산토끼 가족이 새벽부터 구운 소풍 간식이에요. 겉은 바삭하고 속은 폭신해 모두가 좋아한답니다.",
                ),
                item(
                    "raspberry_jam", "산딸기 잼 단지", 56.6, 71.0, 3.0,
                    "돗자리 가운데 오른쪽, 통통한 빨간 산딸기가 가득 든 유리 단지를 찾아보세요.",
                    "산딸기 잼은 여름에 숲에서 딴 산딸기로 만든 잼이에요. 도토리 빵에 발라 먹으면 달콤함이 입안 가득 퍼진답니다.",
                ),
                item(
                    "wooden_flute", "나무 피리", 51.8, 85.6, 5.4,
                    "돗자리 맨 아래쪽, 구슬구슬 구멍이 뚫린 길쭉한 나무 피리를 찾아보세요.",
                    "나무 피리는 다람쥐 할아버지가 깎아 준 악기예요. 불면 숲속 친구들이 모두 모여 노래를 부른답니다.",
                ),
            ],
        },
    ],
}


def check_lengths(t):
    lim = [("title", t["title"], 60), ("subtitle", t["subtitle"], 120)]
    for s in t["intro"]:
        lim.append(("intro", s, 200))
    lim.append(("ending", t["ending"], 400))
    for p in t["pages"]:
        for s in p["story"]:
            lim.append(("story", s, 300))
        lim.append(("congrats", p["congrats"], 400))
        for it in p["items"]:
            lim.append(("name", it["name"], 24))
            lim.append(("hint", it["hint"], 200))
            lim.append(("line", it["line"], 200))
    bad = [(k, len(v), m) for k, v, m in lim if len(v) > m]
    if bad:
        raise SystemExit("길이 초과: %r" % bad)


def main():
    force = "--force" in sys.argv
    check_lengths(THEME)
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    shelves = data.setdefault("shelves", [])
    if SHELF not in shelves:
        if AFTER in shelves:
            shelves.insert(shelves.index(AFTER), SHELF)
        else:
            shelves.append(SHELF)
        print("shelves 에 %r 추가 (위치 %d)" % (SHELF, shelves.index(SHELF)))
    themes = data["themes"]
    idx = next((i for i, t in enumerate(themes) if t.get("id") == TID), None)
    if idx is None:
        themes.append(THEME)
        print("추가:", TID, THEME["title"])
    elif force:
        themes[idx] = THEME
        print("덮어씀:", TID)
    else:
        print("이미 있음(건너뜀):", TID)
    data["updatedAt"] = "2026-12-20T17:20:00+09:00"
    CATALOG.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("테마 %d편 저장 · shelves=%r" % (len(themes), shelves))


if __name__ == "__main__":
    main()
