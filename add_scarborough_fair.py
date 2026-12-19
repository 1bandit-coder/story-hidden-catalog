#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""뮤직비디오 테마 2호(가편) 등록 — 2026-12-20.

  python3 add_scarborough_fair.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_scarborough_fair.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· [헌법] 캐구 — 100% 오리지널 창작 캐릭터·구도·의상(실존 인물·기존 작품 모방 없음)
· "preview": true (관리자 기기에서만 보이는 가편)
· shelf: "🎬 뮤직비디오" (2호)
· 그림은 themes/scarborough_fair/p1.jpg·p2.jpg (1280×853), BGM 은 bgm/bgm_scarborough_fair.mp3
· 성우 음원은 add 후 `python3 make_audio.py --theme scarborough_fair --write-catalog`
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"

SHELF = "🎬 뮤직비디오"
TID = "scarborough_fair"


def item(key, name, x, y, r, hint, line):
    return {
        "key": key,
        "name": name,
        "x": x,
        "y": y,
        "r": r,
        "hint": hint,
        "line": line,
    }


THEME = {
    "id": TID,
    "bgm": "bgm/bgm_scarborough_fair.mp3",
    "title": "스카보로 페어: 네 가지 허브의 약속",
    "subtitle": "안개 낀 장터의 네 가지 허브, 절벽 위 촛불 창가의 오래된 약속",
    "accent": "#2f5d6b",
    "shelf": SHELF,
    "preview": True,
    "cover": "themes/%s/p2.jpg" % TID,
    "coverFocus": [50, 50],
    "intro": [
        "영국 민요 〈스카보로 페어〉의 정취를 담은 오리지널 옛사랑 동화. 안개 낀 바닷가 장터와 절벽 위 등대 창가에서 펼쳐집니다.",
        "1쪽은 안개 낀 스카보로 장터, 2쪽은 바다 절벽 위 등대의 촛불 창가입니다.",
        "파슬리·세이지·로즈마리·타임, 네 가지 허브와 오래된 약속의 소품 네 가지를 찾아 주세요.",
        "소품을 하나 찾을 때마다, 오래 기다린 약속의 기억이 한 소절씩 되살아납니다.",
    ],
    "ending": "그날 밤, 등대 아래 작은 문이 조심스레 두드려졌습니다. 촛불이 흔들리는 창가로 들어선 사람은 오래된 편지 함을 두 손으로 감싸 쥔 에반이었습니다. 네 가지 허브의 향기와 솔기 없는 리넨 셔츠, 가시 없는 장미—오래 기다린 약속은 그렇게 조용히, 그러나 한 번도 잊히지 않고 피어났습니다.",
    "pages": [
        {
            "id": TID + "_p1",
            "title": "안개 낀 스카보로 장터",
            "image": "themes/%s/p1.jpg" % TID,
            "aspect": [1280, 853],
            "story": [
                "안개가 내려앉은 스카보로 항구의 저녁 장터. 약초꾼의 딸 로나는 장대 끝에 매단 등불 아래에서 오늘도 네 가지 허브를 손수 묶어 팔고 있습니다.",
                "파슬리, 세이지, 로즈마리, 타임. 옛사람들은 이 네 가지 허브의 향기가 오래된 약속을 지켜 준다고 믿었습니다.",
                "장터 어귀에는 갈색 코트의 청년이 서 있습니다. 먼 항해에서 돌아온 에반은 망설이다가 로나의 손등에 봉하지 않은 편지 한 장을 쥐여 줍니다.",
                "장터 곳곳에 놓인 네 가지 허브를 모두 찾아 주세요.",
            ],
            "congrats": "네 가지 허브를 모두 찾았습니다. 파슬리, 세이지, 로즈마리, 타임—장터의 향기가 안개를 뚫고 절벽 위 등대의 촛불 창가로 흘러갑니다.",
            "items": [
                item(
                    "parsley_bunch", "파슬리 다발", 15.5, 68.5, 8.5,
                    "왼쪽 약초 좌판 위, 끈으로 가지런히 묶인 싱그러운 초록 파슬리 다발을 찾아보세요.",
                    "로나가 아침마다 손수 묶는 파슬리 다발입니다. 옛사람들은 파슬리가 지친 마음을 맑게 해 준다고 믿었습니다.",
                ),
                item(
                    "sage_leaves", "세이지 잎", 38.2, 60.0, 7.8,
                    "좌판 가운데, 은빛이 도는 넓고 부드러운 잎을 끈으로 묶어 놓은 다발을 찾아보세요.",
                    "솜털처럼 부드러운 세이지 잎입니다. 잊고 싶은 슬픔을 씻어 내고, 오래된 기억을 지켜 준다고 전해집니다.",
                ),
                item(
                    "rosemary_sprig", "로즈마리 가지", 14.8, 44.8, 7.2,
                    "왼쪽 천막 기둥에 거꾸로 매달린, 바늘 모양 잎과 보랏빛 작은 꽃이 달린 가지를 찾아보세요.",
                    "천막 기둥에 매달아 둔 로즈마리 가지입니다. 작은 보랏빛 꽃이 피면, 그리운 사람이 곧 돌아온다는 이야기가 있습니다.",
                ),
                item(
                    "thyme_bouquet", "타임 꽃다발", 33.5, 75.0, 8.0,
                    "앞쪽 바구니에 붉은 리본으로 묶여 있는, 자주빛 작은 꽃이 가득한 꽃다발을 찾아보세요.",
                    "바구니에 담긴 타임 꽃다발입니다. 작고 향기로운 꽃송이가 용기를 준다고 하여, 약속의 꽃이라 불렸습니다.",
                ),
            ],
        },
        {
            "id": TID + "_p2",
            "title": "절벽 위 등대의 촛불 창가",
            "image": "themes/%s/p2.jpg" % TID,
            "aspect": [1280, 853],
            "story": [
                "바다 절벽 위 등대 아래, 작은 다락방 창가에 촛불이 조용히 타오릅니다. 로나는 오래된 나무 편지 함을 열어 봉투를 하나씩 꺼내 읽습니다.",
                "솔기 없는 리넨 셔츠는 에반이 떠나던 밤, 로나가 밤새 바느질해 지어 준 옷입니다. 은빛 낫은 그녀가 산과 들에서 네 가지 허브를 베어 오던 도구입니다.",
                "가시 없는 장미는 에반이 가시를 하나하나 다듬어 창턱에 꽂아 둔 꽃입니다. '이 꽃처럼, 우리 사이에는 아프게 찌르는 것이 없어야 해.'",
                "촛불 창가와 방 안에 놓인 네 가지 소품을 찾아 주세요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았습니다. 촛불이 한 번 일렁이고 닫혀 있던 창이 바람에 열리며, 멀리 등대 불빛이 두 번 반짝입니다. 약속을 기억하는 사람이 돌아왔다는 신호입니다.",
            "items": [
                item(
                    "linen_shirt", "솔기 없는 리넨 셔츠", 31.0, 78.5, 8.6,
                    "왼쪽 나무 의자 위, 가지런히 개켜 놓인 새하얀 리넨 셔츠를 찾아보세요. 이음매가 보이지 않습니다.",
                    "에반이 떠나던 밤, 로나가 밤새 지어 준 솔기 없는 리넨 셔츠입니다. '이 옷처럼, 우리 사이에 이음매가 없기를.'",
                ),
                item(
                    "silver_sickle", "은빛 낫", 22.0, 32.0, 9.5,
                    "왼쪽 위 나무 벽의 고리에 걸린, 초승달처럼 휘어진 은빛 낫을 찾아보세요.",
                    "로나가 약초를 베어 오던 은빛 낫입니다. 날이 닳을수록 오히려 더 환하게 빛난다고 했지요.",
                ),
                item(
                    "thornless_rose", "가시 없는 장미", 58.8, 64.5, 7.2,
                    "창가 돌턱 위, 잎은 싱그러운데 줄기에 가시가 하나도 없는 분홍 장미를 찾아보세요.",
                    "에반이 가시를 하나하나 다듬어 창턱에 꽂아 둔 장미입니다. '이 꽃처럼 우리 사이에는 찌르는 것이 없어야 해.'",
                ),
                item(
                    "letter_chest", "오래된 편지 함", 73.2, 80.5, 10.8,
                    "오른쪽 아래, 뚜껑이 열린 채 편지와 봉투가 가득한 나무 상자를 찾아보세요.",
                    "오랜 세월 오간 편지들이 담긴 나무 상자입니다. 봉하지 않은 마지막 편지가 유난히 새하얗게 빛납니다.",
                ),
            ],
        },
    ],
}


def main():
    force = "--force" in sys.argv
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    shelves = data.setdefault("shelves", [])
    if SHELF not in shelves:
        shelves.append(SHELF)
        print("shelves 에 %r 추가" % SHELF)
    themes = data["themes"]
    idx = next((i for i, t in enumerate(themes) if t.get("id") == THEME["id"]), None)
    if idx is None:
        themes.append(THEME)
        print("추가:", THEME["id"], THEME["title"])
    elif force:
        themes[idx] = THEME
        print("덮어씀:", THEME["id"])
    else:
        print("이미 있음(건너뜀):", THEME["id"])
    data["updatedAt"] = "2026-12-20T08:10:00+09:00"
    CATALOG.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("테마 %d편 저장" % len(themes))


if __name__ == "__main__":
    main()
