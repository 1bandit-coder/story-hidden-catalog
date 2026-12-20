#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🎵 동요 책장 3호 《달빛 자장가: 은구슬 꿈길》 미공개(preview) 테마를 catalog.json 에 넣는다.

  python3 add_lullaby_moon.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_lullaby_moon.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· [헌법] 캐구 — 100% 오리지널 창작 캐릭터·구도·소품
· "preview": true (관리자 기기에서만 보이는 가편)
· shelf: "🎵 동요" (3호 — 산토끼 폐기 뒤 빈자리)
· 그림 : themes/lullaby_moon/p1.jpg (은구슬 창가, 포근한 잠자리)
         themes/lullaby_moon/p2.jpg (구름 언덕을 건너는 꿈길)
· 문구 : 기존 한국어 번안 가사("잘 자라 우리 아가…")를 쓰지 않은 순수 창작 동화 문장
· BGM  : bgm/bgm_lullaby_moon.mp3 (오하 완성형 — 펠트피아노+하프+오르골, 64초·모노·96kbps·-15.0 LUFS)
· 성우 음원은 add 후 `python3 make_audio.py --theme lullaby_moon --write-catalog --force`
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"

SHELF = "🎵 동요"
TID = "lullaby_moon"


def item(key, name, x, y, r, hint, line):
    return {"key": key, "name": name, "x": x, "y": y, "r": r, "hint": hint, "line": line}


THEME = {
    "id": TID,
    "bgm": "bgm/bgm_%s.mp3" % TID,
    "title": "달빛 자장가: 은구슬 꿈길",
    "subtitle": "은구슬 창가 잠자리 · 구름 언덕 꿈길에 숨은 여덟 가지 소품",
    "accent": "#3e4d8f",
    "shelf": SHELF,
    "preview": True,
    "cover": "themes/%s/p1.jpg" % TID,
    "coverFocus": [50, 50],
    "intro": [
        "은구슬 같은 달빛이 창가로 사르르 스며드는 밤이에요. 아늑한 아이 방 창밖 언덕에서는 풀을 뜯다 잠든 아기 양들이 달빛 이불을 덮고 새근새근 잠들어 있답니다.",
        "천장에는 달님 모빌이 살랑살랑 돌고, 침대 베개 곁에는 토끼 애착인형이 잠든 아이를 포근하게 지켜 주고 있어요. 협탁 위에서는 별빛 스탠드가 따뜻한 빛을 퍼뜨리고, 서랍장 위 은구슬 함에는 반짝이는 구슬이 가득 담겨 있지요.",
        "은구슬이 반짝이는 밤이 되면 달빛 자장가를 따라 구름 언덕 너머로 꿈길이 열려요. 잠든 아기 양들이 별빛을 꼭 안은 채 구름처럼 보드라운 언덕을 살포시 건너갑니다.",
        "은구슬 창가 잠자리와 구름 언덕 꿈길, 두 장면에 숨은 여덟 가지 소품을 찾아 주세요. 소품을 하나 찾을 때마다 달빛 자장가 선율이 한 소절씩 포근하게 흘러나옵니다.",
    ],
    "ending": "달빛 자장가가 잔잔하게 흘러갑니다. 구름 언덕 꿈길을 건넌 아기 양들은 별자리 담요를 돌돌 감고, 금빛 초승달 등불 아래 우유 호리병을 사이좋게 나누어 마셨어요. 작은 오두막 창에는 따뜻한 불빛이 반짝이고, 아기 양 방울이 '딸랑' 하고 울리자 구름 위 아기 양들이 꿈속에서 방긋 웃었답니다. 잠든 아이 방 창가로 돌아온 달님 모빌이 살랑 흔들리며 내일 밤 꿈길을 다시 약속했어요.",
    "pages": [
        {
            "id": TID + "_p1",
            "title": "제1쪽 · 은구슬 창가, 포근한 잠자리",
            "image": "themes/%s/p1.jpg" % TID,
            "aspect": [1280, 853],
            "hero": {"name": "잠든 아이", "cx": 27, "cy": 55},
            "story": [
                "은구슬 같은 달빛이 아치형 창가로 사르르 스며드는 아늑한 아이 방. 창밖 달빛 언덕에서는 아기 양 두 마리가 풀을 뜯다 그대로 곤히 잠들어 있습니다.",
                "작은 나무 침대에는 무지개빛 누비이불을 덮은 아이가 새근새근 잠들어 있고, 베개 곁에는 긴 귀를 축 늘어뜨린 하얀 토끼 애착인형이 아이를 지키며 앉아 있어요.",
                "천장 가까이에는 초승달과 작은 별들이 줄줄이 매달린 달님 모빌이 살랑살랑 돌고 있고, 오른쪽 둥근 협탁 위에서는 별 모양 스탠드가 따뜻한 노란빛을 퍼뜨립니다.",
                "왼쪽 아래 나무 상자 위에는 뚜껑이 열린 둥근 은구슬 함이 놓여 있고, 그 안의 은구슬들이 달빛을 받아 진주처럼 반짝이고 있지요.",
                "달님 모빌, 토끼 애착인형, 별빛 스탠드, 은구슬 함 — 네 가지 소품을 모두 찾아 주세요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았어요! 은구슬 함 속 구슬들이 쏟아져 나와 자장가 노랫소리처럼 반짝이더니, 창밖 달빛 언덕으로 은빛 꿈길을 만들었어요. 별빛 스탠드가 한 번 반짝이며 길을 비추자, 잠든 아기 양들이 구름 언덕 너머로 살랑살랑 떠올랐답니다. 토끼 애착인형도 귀를 쫑긋 세우고 그 길을 바라보고 있어요.",
            "items": [
                item(
                    "moon_mobile", "달님 모빌", 33.9, 30.5, 7.0,
                    "천장 가까이, 가느다란 줄에 초승달과 노란 별들이 달랑달랑 매달려 있는 모빌을 찾아보세요.",
                    "달님 모빌은 밤마다 살랑살랑 돌며 아이에게 포근한 꿈길을 알려 준대요. 초승달 하나가 특히 환하게 빛나고 있네요.",
                ),
                item(
                    "bunny_plush", "토끼 애착인형", 22.8, 54.4, 6.0,
                    "침대 베개 곁, 새근새근 잠든 아이 옆에 앉아 긴 귀를 늘어뜨린 하얀 토끼 인형을 찾아보세요.",
                    "긴 귀가 축 늘어진 토끼 애착인형은 아이가 가장 아끼는 친구예요. 잠자리마다 곁을 지키며 무서운 꿈이 오지 않게 해 준답니다.",
                ),
                item(
                    "starlight_lamp", "별빛 스탠드", 83.6, 49.3, 6.5,
                    "오른쪽 둥근 협탁 위, 노란빛을 온 방에 퍼뜨리며 켜져 있는 별 모양 스탠드를 찾아보세요.",
                    "별빛 스탠드는 다섯 모서리마다 별빛을 담아 두고 잔잔히 비춰요. 이 불빛 아래에서는 어떤 아이도 포근한 꿈을 꾼답니다.",
                ),
                item(
                    "silver_bead_box", "은구슬 함", 14.8, 74.8, 7.5,
                    "왼쪽 아래 나무 상자 위, 뚜껑이 열린 둥근 나무 함 안에 진주처럼 반짝이는 은구슬이 가득 담겨 있어요.",
                    "은구슬 함에는 달빛을 모아 만든 구슬들이 가득해요. 구슬 하나를 손에 쥐면 달빛 자장가가 저절로 흘러나온답니다.",
                ),
            ],
        },
        {
            "id": TID + "_p2",
            "title": "제2쪽 · 구름 언덕을 건너는 꿈길",
            "image": "themes/%s/p2.jpg" % TID,
            "aspect": [1280, 853],
            "hero": {"name": "아기 양", "cx": 59, "cy": 71},
            "story": [
                "은빛 달빛이 깔린 밤 들판과 구름처럼 부드러운 언덕 위로 꿈길이 굽이굽이 이어집니다. 하늘에는 별가루 강이 흐르고, 작은 초승달이 오두막 지붕 위로 미소 짓고 있어요.",
                "언덕 곳곳에서 아기 양들이 반짝이는 별을 꼭 껴안고 곤히 잠들어 있습니다. 맨 앞의 아기 양은 목에 빨간 리본을 단 작은 놋 방울을 달고 있고, 오른쪽 아기 양은 별자리를 수놓은 파란 담요를 덮고 있지요.",
                "언덕 꼭대기 구름 위에서도 아기 양 한 마리가 몽글몽글 잠들어 있고, 오른쪽 작은 오두막 창에는 따뜻한 불빛이 환하게 켜져 있습니다.",
                "왼쪽 울타리 기둥에는 금빛 초승달 등불이 매달려 길을 비추고, 오른쪽 아래 그루터기 위에는 푸른 천을 덮은 우유 호리병이 놓여 있어요.",
                "금빛 초승달 등불, 아기 양 방울, 별자리 담요, 우유 호리병 — 네 가지 소품을 모두 찾아 주세요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았어요! 금빛 초승달 등불이 환하게 빛나자 꿈길의 별가루가 사르르 흩날렸어요. 아기 양 방울이 딸랑딸랑 울리고, 별자리 담요가 살랑 펼쳐지더니 우유 호리병에서 달콤한 우유 향이 퍼졌답니다. 아기 양들은 별을 안은 채 구름 언덕을 넘어 포근한 잠자리로 돌아왔어요.",
            "items": [
                item(
                    "crescent_lantern", "금빛 초승달 등불", 15.8, 58.0, 5.5,
                    "왼쪽 울타리 나무 기둥에 줄로 매달려 금빛으로 빛나는 초승달 모양 등불을 찾아보세요.",
                    "금빛 초승달 등불은 꿈길의 입구를 밝혀 주는 작은 등대예요. 이 불빛을 따라가면 아기 양들의 포근한 꿈나라가 나온답니다.",
                ),
                item(
                    "lamb_bell", "아기 양 방울", 57.5, 78.3, 3.0,
                    "맨 앞 가운데, 별을 꼭 안고 잠든 아기 양의 목에 빨간 리본으로 달린 작은 놋 방울을 찾아보세요.",
                    "아기 양 방울은 '딸랑' 하고 맑은 소리를 내며 꿈길을 걷는 아기 양들의 발걸음을 알려 준대요. 잠든 아기 양들도 이 소리만 들으면 방긋 웃는답니다.",
                ),
                item(
                    "constellation_blanket", "별자리 담요", 72.0, 61.8, 7.0,
                    "오른쪽 가운데 언덕, 잠든 아기 양을 덮고 있는 별자리가 수놓인 파란 담요를 찾아보세요.",
                    "별자리 담요에는 밤하늘의 별자리가 금실로 수놓여 있어요. 담요를 덮으면 별들이 꿈속에서 반짝반짝 길을 밝혀 준답니다.",
                ),
                item(
                    "milk_bottle", "우유 호리병", 85.8, 64.5, 4.5,
                    "오른쪽 아래 나무 그루터기 위, 푸른 천으로 목을 감싼 작은 우유 호리병을 찾아보세요.",
                    "우유 호리병에는 자장가를 부르는 달콤한 우유가 담겨 있어요. 아기 양들이 한 모금씩 나누어 마시면 꿈길이 한결 더 포근해진답니다.",
                ),
            ],
        },
    ],
}

# 기존 한국어 번안 가사 문구가 들어가지 않았는지 확인(저작권 완전 회피)
FORBIDDEN = ("잘 자라", "앞뜰", "뒷동산", "새까만 나비", "아가의 꿈에")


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
    text = json.dumps(t, ensure_ascii=False)
    for f in FORBIDDEN:
        if f in text:
            raise SystemExit("기존 번안 가사 문구 포함: %r" % f)


def main():
    force = "--force" in sys.argv
    check_lengths(THEME)
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    shelves = data.setdefault("shelves", [])
    if SHELF not in shelves:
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
    data["updatedAt"] = "2026-12-20T22:35:00+09:00"
    CATALOG.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("테마 %d편 저장 · shelves=%r" % (len(themes), shelves))


if __name__ == "__main__":
    main()
