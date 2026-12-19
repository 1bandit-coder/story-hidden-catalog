#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《비 오는 주말 아지트로 보는 나의 MBTI 테스트》 미공개(preview) MBTI 테마를 catalog.json 에 넣는다.

[헌법] 캐구(캐릭터·구도 변경) — 기존 mbti_four(광장·다락방·사무소·현관)와 겹치지 않는
100% 창작 콘셉트(비 오는 주말 아지트 거실 · 비 갠 옥상 정원)의 오리지널 삽화를 쓴다.

  그림 : themes/mbti_hideout/p1.jpg (비 오는 토요일, 아지트 거실) — E/I · S/N
         themes/mbti_hideout/p2.jpg (비 갠 오후, 옥상 정원)     — T/F · J/P
  BGM  : bgm/bgm_mbti_hideout.mp3 (60초·모노·96kbps·-19.5 LUFS)
  책장 : 🧠 MBTI 테스트 (2호)
"""
import json
import pathlib

TID = "mbti_hideout"
SHELF = "🧠 MBTI 테스트"
P = pathlib.Path(__file__).resolve().parent / "catalog.json"


def item(key, name, icon, trait, x, y, r, hint, line):
    return {
        "key": key, "name": name, "icon": icon, "trait": trait,
        "x": x, "y": y, "r": r, "hint": hint, "line": line,
    }


def page(n, title, story, congrats, items, hx=50, hy=12):
    return {
        "id": "%s_p%d" % (TID, n),
        "title": title,
        "image": "themes/%s/p%d.jpg" % (TID, n),
        "aspect": [1280, 853],
        "hero": {"name": "모아", "cx": hx, "cy": hy},
        "story": story,
        "congrats": congrats,
        "items": items,
        "mode": "mbti",
        "pick": True,
    }


theme = {
    "id": TID,
    "title": "비 오는 주말 아지트로 보는 나의 MBTI 테스트",
    "subtitle": "🧠 그림 심리 · 장면 2개 · 여덟 가지 소품",
    "accent": "#3f6f8f",
    "shelf": SHELF,
    "category": SHELF,
    "mode": "mbti",
    "preview": True,
    "bgm": "bgm/bgm_%s.mp3" % TID,
    "cover": "themes/%s/p1.jpg" % TID,
    "coverFocus": [50, 50],
    "intro": [
        "비가 추적추적 내리는 주말, 우리만의 아지트에 도착했어요.",
        "빗방울 맺힌 거실 창가와 비 갠 뒤의 옥상 정원, 두 장면을 천천히 둘러보세요.",
        "장면마다 ‘가장 먼저 눈이 가는 물건’ 하나를 고르면, 그 선택이 네 글자로 모여요.",
        "두 번의 선택으로 오늘의 나를 닮은 MBTI 유형 카드를 확인해요.",
    ],
    "ending": "두 장면의 선택으로 나의 유형 카드를 확인했어요. 친구와 바꿔 보면 더 재미있어요!",
    "pages": [
        page(
            1, "비 오는 토요일, 아지트 거실",
            [
                "토요일 오후, 아지트 창밖으로 빗줄기가 길게 내려요. 유리창에는 동그란 빗방울이 한가득 맺혔어요.",
                "소파에는 폭신한 담요가 걸쳐 있고, 낮은 탁자 위에는 간식과 놀이가 준비되어 있어요.",
                "빗소리를 들으며 천천히 방 안을 둘러보세요. 가장 먼저 눈이 가는 물건 하나를 골라 주세요.",
            ],
            "좋아요! 이제 창문을 열고 비 갠 옥상 정원으로 가 볼까요?",
            [
                item("board_game", "보드게임 상자", "🎲", "E", 54.5, 70.0, 8.5,
                     "낮은 나무 탁자 위, 알록달록한 판과 주사위가 놓인 상자를 찾아보세요.",
                     "보드게임 상자가 먼저 눈에 들어왔네요. 다 같이 둘러앉아 웃는 게 좋은 E, 외향 쪽이에요."),
                item("diary", "담요 속 일기장", "📔", "I", 81.0, 64.2, 6.3,
                     "소파 오른쪽, 담요에 반쯤 덮인 자물쇠 일기장을 찾아보세요.",
                     "담요 속 일기장이 먼저 손에 잡혔네요. 혼자만의 이야기를 적는 I, 내향 쪽이에요."),
                item("knitting", "뜨개 바구니", "🧶", "S", 17.6, 70.0, 9.0,
                     "창가 왼쪽 바닥, 털실 뭉치와 대바늘이 꽂힌 바구니를 찾아보세요.",
                     "뜨개 바구니에 먼저 손이 갔네요. 직접 짜고 만져 보는 S, 감각 쪽이에요."),
                item("mobile", "우주 모빌", "🪐", "N", 37.5, 28.5, 9.0,
                     "큰 창 앞 천장에 매달린 작은 행성과 별 모빌을 찾아보세요.",
                     "우주 모빌에 먼저 눈이 갔네요. 저 너머를 상상하는 N, 직관 쪽이에요."),
            ],
        ),
        page(
            2, "비 갠 오후, 옥상 정원",
            [
                "비가 그친 옥상 정원에 햇살이 스며들어요. 물웅덩이에 하늘이 반짝이고, 화단은 초록빛이 한결 짙어졌어요.",
                "작은 나무 탁자와 원예 작업대, 양쪽 기둥 사이에 매달린 해먹까지—아지트의 또 다른 얼굴이에요.",
                "마지막 장면이에요. 가장 먼저 눈이 가는 물건 하나를 골라 주세요.",
            ],
            "두 장면의 선택이 끝났어요! 이제 나의 MBTI 유형 카드를 열어 볼까요?",
            [
                item("rain_gauge", "빗물 측정컵", "🌧️", "T", 15.2, 63.0, 6.5,
                     "왼쪽 화단에 꽂힌, 눈금이 그어진 투명한 빗물컵을 찾아보세요.",
                     "빗물 측정컵이 먼저 눈에 들어왔네요. 비가 얼마나 왔는지 재어 보는 T, 사고 쪽이에요."),
                item("flower_gift", "리본 묶은 화분", "💐", "F", 40.5, 55.5, 6.0,
                     "둥근 나무 탁자 위, 리본으로 곱게 묶은 꽃 화분을 찾아보세요.",
                     "리본 묶은 화분이 먼저 눈에 밟혔네요. 누군가에게 건넬 마음을 챙기는 F, 감정 쪽이에요."),
                item("seed_box", "씨앗 봉투 상자", "🌱", "J", 63.8, 45.5, 6.5,
                     "작업대 위, 씨앗 봉투가 반듯하게 줄 맞춰 꽂힌 나무 상자를 찾아보세요.",
                     "반듯하게 정리된 씨앗 상자가 먼저 보였네요. 하나하나 제자리에 두는 J, 판단 쪽이에요."),
                item("hammock", "그늘 해먹", "🪢", "P", 81.5, 52.0, 11.5,
                     "오른쪽 기둥 두 개 사이에 느슨하게 매달린 줄무늬 해먹을 찾아보세요.",
                     "느슨하게 매달린 해먹이 먼저 눈에 들어왔네요. 되는 대로 쉬어 가는 P, 인식 쪽이에요."),
            ],
        ),
    ],
}


def main():
    data = json.loads(P.read_text(encoding="utf-8"))
    themes = [t for t in data["themes"] if t.get("id") != TID]
    themes.append(theme)
    data["themes"] = themes
    data["updatedAt"] = "2026-12-20T07:55:00+09:00"
    P.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("themes=%d, added %s (shelf %s)" % (len(themes), TID, SHELF))


if __name__ == "__main__":
    main()
