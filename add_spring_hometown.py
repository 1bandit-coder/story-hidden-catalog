#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🎵 동요 책장 3호 《고향의 봄: 복숭아꽃 핀 시골 동네》 미공개(preview) 테마를 catalog.json 에 넣는다.

  python3 add_spring_hometown.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_spring_hometown.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· [헌법] 캐구 — 100% 오리지널 창작 캐릭터·구도·소품
· "preview": true (관리자 기기에서만 보이는 가편)
· shelf: "🎵 동요" (3호) — shelves 목록에서 "🇰🇷 한국 전래" 바로 앞에 배치
· 그림 : themes/spring_hometown/p1.jpg (복숭아꽃·살구꽃 만발한 시골 돌담길)
         themes/spring_hometown/p2.jpg (버들잎 피리 부는 봄 냇가 징검다리)
· BGM  : bgm/bgm_spring_hometown.mp3 (60초·모노·96kbps·-19.5 LUFS)
· 성우 음원은 add 후 `python3 make_audio.py --theme spring_hometown --write-catalog`
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"

SHELF = "🎵 동요"
AFTER = "🇰🇷 한국 전래"
TID = "spring_hometown"


def item(key, name, x, y, r, hint, line):
    return {"key": key, "name": name, "x": x, "y": y, "r": r, "hint": hint, "line": line}


THEME = {
    "id": TID,
    "bgm": "bgm/bgm_%s.mp3" % TID,
    "title": "고향의 봄: 복숭아꽃 핀 시골 동네",
    "subtitle": "복숭아꽃·살구꽃 돌담길 · 버들잎 피리 냇가에 숨은 여덟 가지 소품",
    "accent": "#bf4f73",
    "shelf": SHELF,
    "preview": True,
    "cover": "themes/%s/p1.jpg" % TID,
    "coverFocus": [50, 50],
    "intro": [
        "복숭아꽃 피고 살구꽃 피는 봄날 오후, 시골 동네 돌담길에 꽃잎이 흐드러지게 날립니다. 밀짚모자를 쓴 소년과 분홍 저고리를 입은 소녀가 하얀 강아지와 함께 손을 잡고 걸어요.",
        "돌담 사이 나무 대문을 지나면 초가집 마당과 푸른 보리밭이 한눈에 펼쳐집니다. 멀리 산등성이에는 연분홍 복숭아꽃과 하얀 살구꽃이 구름처럼 피어 있지요.",
        "돌담길을 지나 넓은 냇가로 나오면, 연초록 버드나무 가지가 물 위로 길게 늘어져 있습니다. 아이들은 징검다리를 건너고, 버들잎 피리를 불며 종이배를 띄워요.",
        "복숭아꽃 핀 돌담길과 버들잎 피리 냇가, 두 장면에 숨은 여덟 가지 소품을 찾아 주세요. 소품을 하나 찾을 때마다 봄바람처럼 따뜻한 노랫가락이 흘러나옵니다.",
    ],
    "ending": "봄볕이 산등성이 너머로 기울어 갑니다. 돌담길을 걷던 소년과 소녀는 버들잎 피리 소리를 따라 냇가에 다다랐어요. 징검다리를 건너며 종이배를 띄우고, 하얀 나비가 꽃잎 사이를 나풀나풀 춤을 춥니다. '고향의 봄, 꽃 피는 봄!' 노랫가락이 복숭아꽃 핀 언덕을 타고 퍼져 나갔어요. 해 질 녘 초가집 굴뚝에는 저녁 연기가 모락모락 피어오르고, 돌담길에는 꽃잎이 소복소복 쌓여 갑니다. 아이들은 내일 다시 봄을 찾아 나설 약속을 하며 집으로 돌아갔답니다.",
    "pages": [
        {
            "id": TID + "_p1",
            "title": "제1쪽 · 복숭아꽃 핀 돌담길",
            "image": "themes/%s/p1.jpg" % TID,
            "aspect": [1280, 853],
            "hero": {"name": "밀짚모자 소년", "cx": 49, "cy": 70},
            "story": [
                "봄볕이 따사로운 오후, 높은 언덕길에서 내려다본 시골 동네에 복숭아꽃과 살구꽃이 만발했습니다. 초가집마다 노란 볏짚 지붕이 햇살을 받아 반짝이고, 돌담을 따라 분홍 꽃잎이 흩날려요.",
                "밀짚모자를 쓴 소년과 분홍 저고리를 입은 소녀가 손을 꼭 잡고 돌담길을 걸어갑니다. 하얀 강아지도 신이 나서 꼬리를 살랑이며 뒤따르고 있어요.",
                "돌담 사이에는 기와지붕 나무 대문이 반쯤 열려 있고, 왼쪽 담장 아래에는 커다란 옹기 항아리 두 개가 나란히 놓여 있습니다. 오른쪽 초가집 담장에는 하얀 나비 한 마리가 나풀나풀 앉아 있고, 왼쪽 위 하늘가에는 복숭아꽃 가지가 환하게 뻗어 있지요.",
                "복숭아꽃 가지, 옹기 항아리, 나무 대문, 하얀 나비 — 네 가지 소품을 모두 찾아 주세요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았어요! 복숭아꽃 가지가 살랑 흔들리자 분홍 꽃잎이 눈처럼 쏟아졌어요. 하얀 나비가 나무 대문 위로 날아올라 길을 안내하고, 옹기 항아리가 반짝이며 냇가로 가는 길을 가리켰답니다. '이쪽이야!' 소년과 소녀가 강아지와 함께 신나게 돌담길을 내려갔어요.",
            "items": [
                item(
                    "peach_branch", "복숭아꽃 가지", 26.5, 13.0, 8.0,
                    "왼쪽 위 하늘가로 길게 뻗은 가지에, 연분홍 복숭아꽃이 흐드러지게 피어 있어요. 꽃송이들이 옹기종기 모인 가지를 찾아보세요.",
                    "복숭아꽃 가지를 찾았어요! 이 가지에 핀 연분홍 꽃송이는 봄바람이 불 때마다 향긋한 냄새를 풍긴답니다.",
                ),
                item(
                    "onggi_jars", "옹기 항아리", 28.5, 63.5, 2.8,
                    "왼쪽 아래 담장 기와 밑, 뚜껑이 덮인 갈색 항아리 두 개가 나란히 놓여 있어요.",
                    "옹기 항아리는 시골 집 마당에서 빠질 수 없는 살림살이예요. 간장과 된장을 담가 두면 여름 내내 맛있는 밥상이 된답니다.",
                ),
                item(
                    "wooden_gate", "나무 대문", 40.8, 64.5, 4.8,
                    "돌담 사이에 기와지붕을 얹고 반쯤 열려 있는 나무 문을 찾아보세요.",
                    "나무 대문을 '삐걱' 열면 초가집 마당이 나온답니다. 오늘은 꽃바람을 맞으러 소년과 소녀가 문을 활짝 열어 두었네요.",
                ),
                item(
                    "white_butterfly", "하얀 나비", 65.7, 62.7, 2.2,
                    "오른쪽 초가집 앞 푸른 풀숲 위, 하얀 날개를 팔짝이며 날아오르는 작은 나비를 찾아보세요.",
                    "하얀 나비는 복숭아꽃 꿀을 제일 좋아한대요. 나비를 따라가면 봄이 가득한 곳으로 갈 수 있답니다.",
                ),
            ],
        },
        {
            "id": TID + "_p2",
            "title": "제2쪽 · 버들잎 피리 냇가 징검다리",
            "image": "themes/%s/p2.jpg" % TID,
            "aspect": [1280, 853],
            "hero": {"name": "버들피리 소년", "cx": 20, "cy": 71},
            "story": [
                "돌담길을 내려오면 넓고 맑은 냇가가 파노라마처럼 펼쳐집니다. 연초록 버드나무 가지가 물 위로 길게 늘어져 바람에 살랑살랑 흔들리고, 멀리 봄 산과 초록 들판이 이어져요.",
                "냇가 풀밭에 앉은 소년은 버들잎을 입에 대고 나직이 피리를 붑니다. 옆자리 소년은 접은 종이배를 시냇물에 조심스레 띄우고, 또 다른 아이들은 이끼 낀 징검다리를 건너 반대쪽 언덕으로 가고 있지요.",
                "시냇물 위에는 종이배가 둥실둥실 떠 내려가고, 오른쪽 언덕에는 살구꽃 핀 나무 옆으로 나무 울타리가 길게 이어져 있습니다. 맑은 물속에는 동글동글한 조약돌이 반짝이네요.",
                "버들잎 피리, 종이배, 이끼 징검다리, 나무 울타리 — 네 가지 소품을 모두 찾아 주세요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았어요! 버들잎 피리에서 맑은 노랫가락이 흘러나오자 시냇물이 따라 노래했어요. 종이배는 물결을 타고 하얀 물보라를 일으키며 떠 내려가고, 이끼 징검다리와 나무 울타리 너머로 살구꽃 잎이 살포시 날아왔답니다. 아이들의 웃음소리가 냇가 가득 울려 퍼졌어요.",
            "items": [
                item(
                    "willow_leaf_whistle", "버들잎 피리", 21.7, 68.0, 2.5,
                    "왼쪽 버드나무 그늘 아래 앉은 소년이 입에 대고 부는, 연초록 버들잎 피리를 찾아보세요.",
                    "버들잎 피리는 봄날 시냇가에서 늘 불던 시골 아이들의 장난감 악기예요. 작은 잎 하나로 맑고 고운 소리가 난답니다.",
                ),
                item(
                    "paper_boat", "종이배", 46.5, 88.5, 3.3,
                    "맨 아래 가운데, 흰 종이를 접어 만든 배가 시냇물 위에 둥실 떠 있어요.",
                    "종이배는 아이들이 종이를 정성껏 접어 만든 작은 배예요. 물살을 만나면 점점 더 멀리, 냇가 끝까지 흘러간답니다.",
                ),
                item(
                    "mossy_stepping_stone", "이끼 징검다리", 59.7, 68.4, 5.2,
                    "냇가 한가운데, 초록 이끼가 수북이 덮인 커다란 징검다리를 찾아보세요. 아이가 그 위에 올라서 있지요.",
                    "이끼 징검다리는 오래전부터 마을 사람들이 냇가를 건널 때 밟던 디딤돌이에요. 물이 불어도 든든하게 자리를 지킨답니다.",
                ),
                item(
                    "wooden_fence", "나무 울타리", 88.5, 40.5, 5.5,
                    "오른쪽 언덕, 살구꽃 핀 나무 옆을 따라 길게 이어진 나무 울타리를 찾아보세요.",
                    "나무 울타리는 너른 들판과 냇가 길의 경계를 지켜 주는 오래된 울타리예요. 봄이면 여기에 노란 민들레가 지천으로 피어난답니다.",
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
    data["updatedAt"] = "2026-12-20T17:35:00+09:00"
    CATALOG.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("테마 %d편 저장 · shelves=%r" % (len(themes), shelves))


if __name__ == "__main__":
    main()
