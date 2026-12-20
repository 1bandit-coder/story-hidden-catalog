#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🎵 동요 책장 1호 《반짝반짝 작은 별: 밤하늘 별자리 여행》 미공개(preview) 테마를 catalog.json 에 넣는다.

  python3 add_twinkle_star.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_twinkle_star.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· [헌법] 캐구 — 100% 오리지널 창작 캐릭터·구도·소품
· "preview": true (관리자 기기에서만 보이는 가편)
· shelf: "🎵 동요" (1호) — shelves 목록에서 "🇰🇷 한국 전래" 바로 앞에 배치
· 그림 : themes/twinkle_star/p1.jpg (별빛 다락 창가)
         themes/twinkle_star/p2.jpg (은하수 구름 배 여행)
· BGM  : bgm/bgm_twinkle_star.mp3 (60초·모노·96kbps·-19.5 LUFS)
· 성우 음원은 add 후 `python3 make_audio.py --theme twinkle_star --write-catalog`
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"

SHELF = "🎵 동요"
AFTER = "🇰🇷 한국 전래"
TID = "twinkle_star"


def item(key, name, x, y, r, hint, line):
    return {"key": key, "name": name, "x": x, "y": y, "r": r, "hint": hint, "line": line}


THEME = {
    "id": TID,
    "bgm": "bgm/bgm_%s.mp3" % TID,
    "title": "반짝반짝 작은 별: 밤하늘 별자리 여행",
    "subtitle": "별빛 다락 창가 · 은하수 구름 배 위에 숨은 여덟 가지 소품",
    "accent": "#22306b",
    "shelf": SHELF,
    "preview": True,
    "cover": "themes/%s/p1.jpg" % TID,
    "coverFocus": [50, 50],
    "intro": [
        "반짝반짝 작은 별, 하늘에 총총. 잠자리에 들기 전, 별이와 하늘이는 다락방 창가에 모여 밤하늘을 올려다봅니다.",
        "다락방 구석 낡은 황동 망원경을 들여다보니, 별빛이 흐르는 은하수 너머로 달빛 구름 배 한 척이 보였어요.",
        "한밤의 별자리 나라로 떠난 두 아이. 별빛 다락방과 은하수 구름 배, 두 장면에 숨은 여덟 가지 소품을 찾아 주세요.",
        "소품을 하나 찾을 때마다 작은 별 하나가 반짝이며, 여행의 길을 밝혀 줍니다.",
    ],
    "ending": "은하수 구름 배는 별 등불이 반짝이는 포구에 닿았습니다. 별이는 황금 별자리 나침반을 품에 안고, 하늘이는 북두칠성 국자를 가리키며 웃었어요. 작은 여우와 황금 물고기 별자리가 긴 꼬리를 흔들며 작별 인사를 했습니다. 다락방 창가에 돌아온 두 아이는 노란 고양이와 함께 이불 속으로 쏙 들어갔습니다. '반짝반짝 작은 별, 오늘 밤도 고마워!' 잠이 든 아이들의 꿈속에서 별자리 여행은 매일 밤 다시 시작된답니다.",
    "pages": [
        {
            "id": TID + "_p1",
            "title": "제1쪽 · 별빛 다락 창가",
            "image": "themes/%s/p1.jpg" % TID,
            "aspect": [1280, 853],
            "hero": {"name": "별이", "cx": 43, "cy": 50},
            "story": [
                "달빛이 스며드는 아늑한 다락방. 커다란 아치형 창가 앞에서 별이와 하늘이가 무릎을 꿇고 밤하늘을 바라봅니다. 하늘이는 황동 망원경에 한쪽 눈을 대고 있어요.",
                "창틀에는 노란 고양이가 나른하게 앉아 별빛을 등에 받고 있고, 창가 화분에는 하얀 들꽃이 활짝 피었습니다.",
                "다락방 기둥에는 별이가 접어 만든 종이별 모빌이 바람에 살랑이고, 작은 침대 위에는 별 모양 베개가 놓여 있습니다. 둥근 나무 상자 위에는 별빛이 담긴 유리병이 환하게 빛나고 있지요.",
                "아치형 창가의 황동 망원경, 종이별 모빌, 별 모양 베개, 별빛 유리병 — 네 가지 소품을 모두 찾아 주세요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았어요! 별빛 유리병 속 작은 별들이 뿅뿅 쏟아져 나오더니, 다락방 창밖으로 반짝이는 길을 만들었습니다. 노란 고양이가 '야옹' 하고 울자, 은하수 구름 배가 창가 앞에 미끄러지듯 다가왔어요.",
            "items": [
                item(
                    "brass_telescope", "황동 망원경", 66.0, 48.5, 5.2,
                    "아치형 창가 오른쪽, 하늘이가 한쪽 눈을 대고 밤하늘을 보는 긴 황동 망원경을 찾아보세요.",
                    "다락방 구석에서 찾은 황동 망원경이에요. 이 망원경으로 보면 은하수 너머 별자리 여행길이 보인답니다.",
                ),
                item(
                    "paper_star_mobile", "종이별 모빌", 39.0, 33.5, 5.5,
                    "다락방 천장 기둥에 매달려 사각사각 흔들리는, 금색과 은색 종이별 여러 개를 찾아보세요.",
                    "별이가 밤마다 직접 접은 종이별 모빌이에요. 바람이 불면 작은 별들이 제일 먼저 반짝인답니다.",
                ),
                item(
                    "star_pillow", "별 모양 베개", 33.6, 50.4, 2.8,
                    "왼쪽 작은 침대 위, 노란 별 모양으로 도톰하게 솟은 베개를 찾아보세요.",
                    "별 모양 베개는 별이가 가장 아끼는 물건이에요. 이 베개에 기대면 반짝반짝 작은 별 꿈을 꾼다지요.",
                ),
                item(
                    "star_jar", "별빛 유리병", 26.8, 71.5, 5.2,
                    "아래 왼쪽 둥근 나무 상자 위, 금빛 작은 별들이 가득 담긴 유리병을 찾아보세요.",
                    "유리병마다 밤에 모은 별빛이 가득 담겨 있어요. 이 별빛이 은하수 구름 배를 불러 준답니다.",
                ),
            ],
        },
        {
            "id": TID + "_p2",
            "title": "제2쪽 · 은하수 구름 배 여행",
            "image": "themes/%s/p2.jpg" % TID,
            "aspect": [1280, 853],
            "hero": {"name": "별이", "cx": 44, "cy": 56},
            "story": [
                "밤하늘 가득 은하수가 흐릅니다. 초승달 모양 구름 배를 탄 별이와 하늘이는 보드라운 구름 돛을 타고 별자리 나라로 미끄러져 갑니다.",
                "하늘이는 손에 쥔 황금 별자리 나침반을 돌려 보며 환하게 웃고, 별이는 구름 배 앞머리에 매달린 별 모양 등불을 가리킵니다.",
                "위쪽 하늘에는 국자 모양의 북두칠성과 황금 물고기 별자리가 금빛 선으로 이어져 있고, 구름 사이에는 작은 여우 별자리가 살금살금 걸어가고 있지요.",
                "북두칠성 국자 별자리, 황금 물고기 별자리, 작은 여우 별자리, 별 모양 등불 — 네 가지 소품을 찾아 주세요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았어요! 북두칠성 국자가 반짝이며 길을 가리키고, 황금 물고기와 작은 여우 별자리가 꼬리를 흔들어요. 별 등불이 환하게 빛나자 구름 배는 다시 다락방 창가로 미끄러져 돌아갑니다.",
            "items": [
                item(
                    "big_dipper", "북두칠성 국자 별자리", 28.6, 24.8, 12.2,
                    "왼쪽 위 밤하늘, 금빛 선으로 이어진 일곱 별이 국자 모양을 이루고 있어요.",
                    "북두칠성은 북쪽 하늘에서 길을 알려 주는 일곱 별이에요. 국자 손잡이 끝별을 따라가면 별자리 나라가 나온답니다.",
                ),
                item(
                    "golden_fish", "황금 물고기 별자리", 76.8, 27.4, 8.8,
                    "오른쪽 위 밤하늘, 통통한 몸에 꼬리를 흔드는 금빛 물고기 모양 별자리를 찾아보세요.",
                    "황금 물고기 별자리는 은하수 강을 헤엄치며 구름 배가 길을 잃지 않게 지켜 준대요.",
                ),
                item(
                    "little_fox", "작은 여우 별자리", 75.8, 59.3, 6.3,
                    "오른쪽 아래 구름 사이, 뾰족한 귀와 복슬복슬한 꼬리를 가진 금빛 여우 별자리를 찾아보세요.",
                    "작은 여우 별자리는 밤하늘을 살금살금 걸으며 잃어버린 별빛을 하나씩 찾아 모은답니다.",
                ),
                item(
                    "star_lantern", "별 모양 등불", 22.6, 70.5, 4.2,
                    "구름 배 앞머리에 따뜻한 노란빛을 내며 매달린 별 모양 등불을 찾아보세요.",
                    "구름 배 앞머리의 별 등불은 어두운 은하수에서도 길을 잃지 않게 비춰 주는 작은 등대예요.",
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
