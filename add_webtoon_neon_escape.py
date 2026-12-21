#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""✨ 환상 모험 책장 《네온 루프탑: 10초의 탈출》 (webtoon_neon_escape) 미공개(preview) 테마를 catalog.json 에 넣는다.

  python3 add_webtoon_neon_escape.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_webtoon_neon_escape.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· [헌법] 캐구 — 100% 오리지널 창작 캐릭터·구도·소품 (말풍선·글자 없음)
· "preview": true (관리자 기기에서만 보이는 가편)
· shelf: "✨ 환상 모험"
· 그림 : themes/webtoon_neon_escape/p1.jpg (빗속 네온 골목 추격전·폭발, 1280×720 16:9)
         themes/webtoon_neon_escape/p2.jpg (폭우 옥상 난간 대치·폭발, 1280×720 16:9)
· BGM  : bgm/bgm_webtoon_neon_escape.mp3 (사이버펑크 액션 신스, 60초·모노·96kbps·-15.0 LUFS)
· 엔딩 : themes/webtoon_neon_escape/ending.mp4 (8초·H.264/AAC faststart·-16 LUFS·폭발/엔진/와이어 SFX)
· 성우 음원은 add 후 `python3 make_audio.py --theme webtoon_neon_escape --write-catalog --force`
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
THEME_JSON = ROOT / "themes" / "webtoon_neon_escape" / "theme.json"

SHELF = "✨ 환상 모험"
TID = "webtoon_neon_escape"


def item(key, name, x, y, r, hint, line, drag=None):
    d = {"key": key, "name": name, "x": x, "y": y, "r": r, "hint": hint, "line": line}
    if drag is not None:
        d["dragTarget"] = drag
    return d


THEME = {
    "id": TID,
    "bgm": "bgm/bgm_%s.mp3" % TID,
    "endingVideo": "themes/%s/ending.mp4" % TID,
    "title": "네온 루프탑: 10초의 탈출",
    "subtitle": "빗속 네온 골목 추격전에서 폭발하는 옥상 탈출까지 — 숨은 8가지 소품을 찾아라!",
    "accent": "#ff2e88",
    "shelf": SHELF,
    "preview": False,
    "cover": "themes/%s/p1.jpg" % TID,
    "coverFocus": [50, 50],
    "intro": [
        "빗줄기 가로지르는 네온 골목, 검은 추격차의 엔진 굉음이 밤을 찢는다. 쾅—! 골목 끝에서 거대한 폭발이 터지고, 히어로는 오토바이를 기울여 스피드 라인 속으로 사라진다.",
        "10초 뒤 도시의 전력이 통째로 꺼진다. 남은 탈출구는 폭우가 휘몰아치는 고층 옥상, 그 너머로 뻗은 단 하나의 와이어뿐이다.",
        "폭발 섬광과 번개가 번쩍이는 두 장면에 숨은 여덟 가지 소품 — 은빛 마스터키, 전원 차단 레버, 연막 캡슐, 갈고리 로프, 그리고 옥상의 네 가지 장비를 찾아라!",
        "소품을 찾을 때마다 웹툰 효과음처럼 짜릿한 액션 음원이 터진다. 10초의 카운트다운, 지금 시작한다!",
    ],
    "ending": "쉬익—! 와이어가 발사되고 히어로가 난간을 박차고 폭발하는 옥상에서 빗속 네온 도시 하늘로 몸을 던진다. 쾅! 등 뒤로 거대한 불기둥이 치솟고 검은 차가 공중으로 날아오른다. 강철 와이어를 타고 네온 간판 사이를 활강— 번개가 하늘을 가르고 빗줄기가 갈라진다. 10초의 카운트다운이 0이 되는 순간, 히어로는 도시의 어둠 속으로 완전히 사라졌다. 탈출 성공.",
    "pages": [
        {
            "id": TID + "_p1",
            "title": "제1쪽 · 폭발하는 네온 골목 추격전",
            "image": "themes/%s/p1.jpg" % TID,
            "aspect": [1280, 720],
            "story": [
                "콰아앙—! 빗줄기 가로지르는 네온 골목, 검은 추격차의 헤드라이트가 어둠을 찢는다. 엔진 굉음이 골목을 울리고, 타이어가 젖은 아스팔트를 긁어대며 하얀 물보라를 뿜는다.",
                "쉬이익—! 검은 세단이 드리프트로 코너를 돌자 뒤편에서 거대한 폭발이 터진다. 쾅! 주황빛 불덩어리가 골목을 집어삼키고, 유리 파편이 비처럼 쏟아진다.",
                "히어로는 오토바이를 깊게 기울여 물웅덩이를 가른다. 네온 간판 불빛이 일렁이는 젖은 아스팔트 위로 스피드 라인이 번쩍인다.",
                "10초 뒤 도시의 전력이 꺼진다. 그 전에 숨은 네 가지 — 은빛 마스터키, 전원 차단 레버, 연막 캡슐, 갈고리 로프를 찾아라!",
            ],
            "congrats": "쾅—! 네 가지 소품을 모두 찾았다! 마스터키가 반짝이고, 전원 차단 레버가 쿵 떨어지자 골목의 전광판이 꺼진다. 퍼석— 연막 캡슐이 깔리고, 쉬익— 갈고리 로프가 옥상 난간에 착 걸렸다. 이제 폭우 속 옥상으로 올라갈 차례다!",
            "items": [
                item(
                    "silver_master_key", "은빛 마스터키", 12.2, 75.0, 7.5,
                    "왼쪽 아래 나무 상자 위, 네온 불빛을 반사하며 반짝이는 은빛 열쇠를 찾아보세요.",
                    "쉬익—! 한 번 돌리면 도시 전력망의 잠금이 풀리는 마스터키. 10초 카운트다운의 시작점이다.",
                ),
                item(
                    "power_cut_lever", "전원 차단 레버", 89.5, 23.0, 7.0,
                    "오른쪽 붉은 벽면의 배전함, 빨간 손잡이가 달린 커다란 레버를 찾아보세요.",
                    "쿵—! 레버를 내리면 골목의 전광판과 경보기가 일제히 꺼진다. 어둠이 열리며 탈출 경로가 드러난다.",
                ),
                item(
                    "smoke_capsule", "연막 캡슐", 41.0, 87.0, 5.5,
                    "화면 아래 한가운데, 젖은 아스팔트 위에서 청록빛 연기를 뿜는 원통을 찾아보세요.",
                    "퍼석—! 바닥에 떨어뜨리면 짙은 연막이 골목을 덮쳐 추격차의 시야를 통째로 지운다.",
                ),
                item(
                    "grappling_rope", "갈고리 로프", 8.5, 31.0, 13.5,
                    "왼쪽 벽면에 둥글게 감긴 밧줄과 아래로 늘어진 세 갈래 쇠갈고리를 찾아보세요.",
                    "쉬익—! 던지면 세 갈래 갈고리가 철제 난간에 착 달라붙는다. 옥상으로 오르는 단 하나의 길.",
                ),
            ],
        },
        {
            "id": TID + "_p2",
            "title": "제2쪽 · 폭발하는 옥상, 10초의 카운트다운",
            "image": "themes/%s/p2.jpg" % TID,
            "cleanBg": "themes/%s/p2_bg.jpg" % TID,
            "aspect": [1280, 720],
            "story": [
                "쉬이익—! 폭우가 휘몰아치는 고층 옥상. 헬리패드 한가운데 선 히어로와 가면의 적이 난간 너머 불타는 폭발을 등지고 마주 선다.",
                "쿠르릉—! 번개가 밤하늘을 가르고, 헬리콥터 서치라이트가 빗속을 훑는다. 뒤편에서는 검은 차가 거대한 폭발과 함께 공중으로 튀어 오른다. 쾅!",
                "손에 쥔 붉은 신호탄이 치이익— 타오른다. 와이어를 걸고 난간을 넘을 시간은 단 10초.",
                "폭발 섬광과 유리 파편 사이에 숨은 네 가지 — 와이어 하네스, 붉은 신호탄, 암호 메모리칩, 비상 카라비너를 찾아라!",
            ],
            "congrats": "철컥—! 네 가지를 모두 찾았다! 와이어 하네스를 조이고 카라비너를 케이블에 걸자 활강로가 완성된다. 삐빅— 메모리칩이 암호를 해독하고, 치이익— 붉은 신호탄이 빗속을 갈랐다. 이제 난간을 넘을 시간이다!",
            "items": [
                item(
                    "wire_harness", "와이어 하네스", 24.2, 54.5, 6.5,
                    "히어로의 가슴과 허리를 두른 스트랩, 옆구리의 철제 와이어 릴을 찾아보세요.",
                    "철컥! 와이어 하네스를 조이자 강철 케이블이 팽팽하게 당겨진다. 옥상에서 도시로 뛰어내릴 준비 완료.",
                ),
                item(
                    "red_flare", "붉은 신호탄", 42.5, 60.0, 6.5,
                    "히어로의 왼손에 타오르는 붉은 불꽃, 신호탄을 찾아보세요.",
                    "치이익—! 붉은 불꽃이 빗속을 가르며 탈출 신호를 보낸다. 10초 카운트다운이 시작됐다.",
                ),
                item(
                    "cipher_memory_chip", "암호 메모리칩", 60.0, 80.0, 4.5,
                    "헬리패드 한가운데, 파란 빛을 내뿜는 작은 사각 칩을 찾아보세요.",
                    "삐빅—! 칩이 파란 회로를 깜빡이며 암호를 해독한다. 도시 전력망을 장악할 마지막 열쇠다.",
                ),
                item(
                    "emergency_carabiner", "비상 카라비너", 87.8, 82.0, 7.5,
                    "오른쪽 앞 난간의 강철 케이블에 걸린 주황색 카라비너를 찾아보세요.",
                    "철커덩—! 카라비너를 케이블에 걸면 와이어 활강로가 완성된다. 이제 난간을 넘으면 탈출이다!",
                    drag={"x": 75.0, "y": 89.4, "r": 6.0, "label": "난간 와이어에 카라비너 걸기"},
                ),
            ],
        },
    ],
}


def check_lengths(t):
    lim = [("title", t["title"], 60), ("subtitle", t["subtitle"], 120)]
    for s in t["intro"]:
        lim.append(("intro", s, 200))
    for p in t["pages"]:
        for s in p["story"]:
            lim.append(("story", s, 300))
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
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    data["updatedAt"] = now.replace(microsecond=0).isoformat()
    CATALOG.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    THEME_JSON.write_text(json.dumps(THEME, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("테마 %d편 저장 · updatedAt=%s" % (len(themes), data["updatedAt"]))


if __name__ == "__main__":
    main()
