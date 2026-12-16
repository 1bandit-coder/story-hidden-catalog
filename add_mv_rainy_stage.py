#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""뮤직비디오 테마 1편(가편) 등록 — 2026-12-16.

  python3 add_mv_rainy_stage.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_mv_rainy_stage.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· "preview": true (관리자 기기에서만 보이는 가편)
· shelf: "🎬 뮤직비디오" (shelves 에도 새 책장으로 추가)
· 그림은 themes/mv_rainy_stage/p1.jpg·p2.jpg (1280×853), BGM 은 bgm/bgm_mv_rainy_stage.mp3
· 엔딩 영상은 themes/mv_rainy_stage/ending.mp4 (4초, 2쪽 기반)
· 성우 음원은 add 후 `python3 make_audio.py --theme mv_rainy_stage --write-catalog`
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"

SHELF = "🎬 뮤직비디오"
TID = "mv_rainy_stage"

THEME = {
    "id": TID,
    "bgm": "bgm/bgm_mv_rainy_stage.mp3",
    "title": "비 오는 밤의 앙코르: 무대 위 마지막 노래",
    "subtitle": "네온 거리 가로등 아래 한 자루 기타, 5년 만에 다시 켜진 무대",
    "accent": "#3a2d7c",
    "shelf": SHELF,
    "preview": True,
    "cover": "themes/%s/p2.jpg" % TID,
    "endingVideo": "themes/%s/ending.mp4" % TID,
    "coverFocus": [50, 48],
    "intro": [
        "5년 전 비 오는 밤, 서울의 어느 골목 가로등 아래. 하린은 젖은 기타 한 자루만 안고 노래를 불렀습니다. 지나가는 사람도, 관객도 없었지만 그날의 노래는 누군가의 카세트 테이프에 담겼습니다.",
        "5년 뒤, 그 테이프 한 장이 콘서트 홀 기획자의 책상 위에 놓입니다. '이 노래를 부른 사람을 찾습니다.' 하린은 앙코르 무대의 주인공으로 초대됩니다.",
        "1쪽은 비 내리는 네온 거리, 2쪽은 스포트라이트가 켜진 콘서트 무대입니다. 소품을 하나 찾을 때마다 그날 밤의 기억이 한 소절씩 되살아납니다.",
        "2쪽에서 앙코르 마이크를 무대 스탠드에, 빛나는 악보를 피아노 악보대에 끌어다 놓으면 마지막 무대가 완성됩니다.",
    ],
    "ending": "앙코르가 끝나고 객석의 불빛이 하나둘 꺼질 무렵, 맨 뒷줄에서 한 사람이 일어나 손을 흔듭니다. 5년 전 그 비 오는 밤, 하린의 노래를 카세트 테이프에 담아 간 사람이었습니다. 그날의 빗소리는 이제 수천 개의 팬라이트로 돌아왔습니다. 한 곡의 노래는 누군가의 밤을 건너, 마침내 제 무대를 찾았습니다.",
    "pages": [
        {
            "id": TID + "_p1",
            "title": "제1쪽 · 비 오는 밤, 네온 거리",
            "image": "themes/%s/p1.jpg" % TID,
            "aspect": [1280, 853],
            "story": [
                "비가 내리는 골목, 가로등 하나가 노란 원을 그리며 주변을 밝힙니다. 5년 전 이 자리에서 하린은 케이스에 동전 몇 닢을 받으며 매일 밤 노래를 불렀습니다.",
                "가로등 아래 기타 한 자루가 의자에 기대어 있고, 열린 케이스 안에는 빗방울이 맺혀 있습니다. 골목 벽에는 파란 음표 네온이 오늘도 켜져 있습니다.",
                "벽돌 단 위에는 누군가 두고 간 카세트 테이프 하나. 빨간 우산은 접힌 채 기타 케이스 옆에 세워져 있습니다.",
                "비 오는 밤의 다섯 가지 소품을 찾아 주세요.",
            ],
            "congrats": "다섯 가지를 모두 찾았습니다. 그날 밤의 빗소리와 네온 불빛이 손끝에 남은 듯합니다. 이제 그 노래가 기다리는 무대로 가 볼까요?",
            "items": [
                {
                    "key": "neon_sign",
                    "name": "파란 음표 네온사인",
                    "x": 4.5,
                    "y": 35.2,
                    "r": 6.5,
                    "hint": "왼쪽 건물 벽에 세로로 걸린, 파란 빛으로 빛나는 음표 간판을 찾아보세요.",
                    "line": "하린이 버스킹을 시작한 골목의 표지입니다. 이 네온이 켜지면 그날의 노래가 시작된다는 뜻이었습니다.",
                },
                {
                    "key": "acoustic_guitar",
                    "name": "어쿠스틱 기타",
                    "x": 27.2,
                    "y": 63.5,
                    "r": 11.0,
                    "hint": "가로등 아래 나무 의자에 기대어 선, 갈색 나무 결의 기타를 찾아보세요.",
                    "line": "5년 전에도, 지금도 하린의 노래를 받쳐 준 기타입니다. 줄 하나가 조금 늘어져 있습니다.",
                },
                {
                    "key": "cassette_tape",
                    "name": "카세트 테이프",
                    "x": 70.7,
                    "y": 63.5,
                    "r": 5.5,
                    "hint": "오른쪽 벽돌 단 위, 하얀 라벨이 붙은 작은 테이프를 찾아보세요.",
                    "line": "그날 밤 낯선 사람이 조용히 놓고 간 테이프입니다. 라벨에는 곡 이름 대신 '비 오는 밤'이라는 한 줄만 적혀 있었습니다.",
                },
                {
                    "key": "red_umbrella",
                    "name": "접힌 빨간 우산",
                    "x": 46.1,
                    "y": 81.0,
                    "r": 7.5,
                    "hint": "기타 케이스 오른쪽에 세워 둔, 빨간 천이 접힌 우산을 찾아보세요.",
                    "line": "비를 피하라고 쥐여 주고 간 우산입니다. 손잡이에 아직 그 밤의 빗물 냄새가 남은 것 같습니다.",
                },
                {
                    "key": "guitar_case",
                    "name": "열린 기타 케이스",
                    "x": 37.7,
                    "y": 83.9,
                    "r": 10.0,
                    "hint": "화면 아래 가운데, 안쪽이 붉은 천으로 덮인 열린 케이스와 동전을 찾아보세요.",
                    "line": "동전 몇 닢이 든 기타 케이스입니다. 관객은 셋뿐이었지만, 하린은 그 밤을 지금도 가장 많은 박수를 받은 밤으로 기억합니다.",
                },
            ],
        },
        {
            "id": TID + "_p2",
            "title": "제2쪽 · 스포트라이트, 앙코르 무대",
            "image": "themes/%s/p2.jpg" % TID,
            "aspect": [1280, 853],
            "story": [
                "무대 위 황금빛 스포트라이트가 한 줄로 내려옵니다. 5년 전 골목의 작은 가로등 불빛이 이제는 천장 높은 콘서트 홀을 가득 채웁니다.",
                "정중앙에는 아직 주인을 기다리는 빈 마이크 스탠드 하나. 왼쪽 의자 위에는 은빛 빈티지 마이크가 놓여 있습니다.",
                "피아노 옆 의자에는 은은하게 빛나는 펼친 악보가, 객석에는 별 모양 팬라이트가 반짝입니다. 바닥 모니터 옆에는 손글씨 셋리스트도 떨어져 있습니다.",
                "무대의 다섯 가지를 찾고, 앙코르 마이크를 무대 중앙 스탠드로, 빛나는 악보를 그랜드 피아노 악보대 위로 끌어다 놓아 마지막 무대를 완성해 주세요.",
            ],
            "congrats": "다섯 가지를 모두 찾았습니다! 마이크가 스탠드에 올라가고 악보가 피아노 위에 놓이자, 객석의 팬라이트가 파도처럼 흔들립니다. 이제 첫 소절만 남았습니다.",
            "items": [
                {
                    "key": "encore_mic",
                    "name": "은빛 무대 마이크",
                    "x": 18.8,
                    "y": 68.0,
                    "r": 5.5,
                    "dragTarget": {
                        "x": 50.0,
                        "y": 55.0,
                        "r": 11.0,
                        "label": "무대 중앙 마이크 스탠드",
                    },
                    "hint": "왼쪽 나무 의자 위, 둥근 머리가 은빛으로 반짝이는 마이크를 찾아보세요.",
                    "line": "5년 전 골목에서 썼던 것과 같은 빈티지 마이크입니다. 무대 중앙 스탠드로 끌어다 놓아 주세요.",
                },
                {
                    "key": "glowing_score",
                    "name": "빛나는 악보",
                    "x": 62.5,
                    "y": 71.0,
                    "r": 6.5,
                    "dragTarget": {
                        "x": 78.9,
                        "y": 61.9,
                        "r": 10.0,
                        "label": "그랜드 피아노 악보대",
                    },
                    "hint": "피아노 왼쪽 의자 위, 따뜻한 빛을 내는 펼친 악보를 찾아보세요.",
                    "line": "그날 밤의 노래가 오선지 위에 또렷하게 적혀 있습니다. 그랜드 피아노 악보대 위로 끌어다 놓아 주세요.",
                },
                {
                    "key": "star_fanlight",
                    "name": "별 모양 팬라이트",
                    "x": 36.1,
                    "y": 91.7,
                    "r": 6.0,
                    "hint": "객석 아래쪽, 노란 별 모양으로 유난히 밝게 빛나는 응원봉을 찾아보세요.",
                    "line": "관객 한 명이 흔드는 별 모양 팬라이트입니다. 5년 전 골목에서 하린의 노래를 듣던 단 한 명의 관객을 닮았습니다.",
                },
                {
                    "key": "spotlight",
                    "name": "무대 스포트라이트",
                    "x": 50.0,
                    "y": 7.2,
                    "r": 6.5,
                    "hint": "화면 맨 위 천장 중앙, 황금빛 빛줄기를 뿜는 조명을 찾아보세요.",
                    "line": "무대 전체를 비추는 주 스포트라이트입니다. 오늘 밤 이 빛은 정해진 주연이 아니라, 5년을 기다린 노래를 위해 켜졌습니다.",
                },
                {
                    "key": "setlist",
                    "name": "손글씨 셋리스트",
                    "x": 15.0,
                    "y": 81.4,
                    "r": 4.8,
                    "hint": "왼쪽 아래 무대 모니터 옆, 삐뚤게 놓인 종이 한 장을 찾아보세요.",
                    "line": "오늘 공연의 곡 목록입니다. 맨 마지막 줄에는 '앙코르 — 비 오는 밤'이라고 손글씨로 적혀 있습니다.",
                },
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
    data["updatedAt"] = "2026-12-16T18:45:00+09:00"
    CATALOG.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("테마 %d편 저장" % len(themes))


if __name__ == "__main__":
    main()
