#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""💕 연애 1호 《솔로 하우스: 첫눈에 들킨 속마음》 — 순정만화 리뉴얼(v2.0.14 match).

catalog.json 의 solo_heart_signal 테마를 통째로 갈아 끼운다(이미 있으면 내용만 갱신).
그림: themes/solo_heart_signal/cover.jpg(900×1200) · p1.jpg · p2.jpg(1280×853)
       cleanBg p1_bg.jpg · p2_bg.jpg · 종이 인형 chars/*.png (230×420 투명)
BGM : bgm/bgm_solo_heart_signal.mp3 (기존 로맨틱 어쿠스틱 기타+피아노 유지)

v2.0.14 — 💕 연애 추리(mode: "match"):
  · matchChars 8명(여 4 · 남 4) — 하린·서아·유나·채원 / 준서·도윤·태오·시온
  · matchPairs 3쌍 — 1쪽 소품 → 2쪽 소품 (3단계 펼침면 짝짓기, 미끼 쪽지는 제외 = 튕겨 돌아감)
  · matchLinks 5개 — 4단계 마음의 화살표 (진심 2커플 + 엇갈리는 화살표)
  · matchCouples 2쌍 — 하린↔준서(주인공) · 태오↔유나
  · matchAudio 5키 — p3Intro·p3Wrong·p3Done·p4Intro·p4Wrong

    python3 add_solo_heart_signal.py
"""
import json
import os
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(ROOT, "catalog.json")
TID = "solo_heart_signal"

ICONS = {
    "scarf": "🧣", "hot_pack": "♨️", "water_bottle": "💧", "bait_note": "📝",
    "heart_omurice": "🍳", "couple_mug": "☕", "hand_letter": "💌", "date_ticket": "🎟️",
}


def item(key, name, x, y, r, hint, line, page):
    return {
        "key": key,
        "name": name,
        "x": x,
        "y": y,
        "r": r,
        "hint": hint,
        "line": line,
        "audio": {"f": f"themes/{TID}/audio/f/p{page}_{key}.mp3",
                  "m": f"themes/{TID}/audio/m/p{page}_{key}.mp3"},
        "hintAudio": {"f": f"themes/{TID}/audio/f/p{page}_{key}_hint.mp3",
                      "m": f"themes/{TID}/audio/m/p{page}_{key}_hint.mp3"},
        "icon": ICONS[key],
    }


def pair(pid, left, right, line):
    return {
        "id": pid, "left": left, "right": right, "line": line,
        "audio": {"f": f"themes/{TID}/audio/f/m3_{pid}.mp3",
                  "m": f"themes/{TID}/audio/m/m3_{pid}.mp3"},
    }


def link(fr, itk, line):
    return {
        "from": fr, "item": itk, "line": line,
        "audio": {"f": f"themes/{TID}/audio/f/m4_{fr}.mp3",
                  "m": f"themes/{TID}/audio/m/m4_{fr}.mp3"},
    }


def couple(ids, line, n):
    return {
        "ids": ids, "line": line,
        "audio": {"f": f"themes/{TID}/audio/f/couple_{n}.mp3",
                  "m": f"themes/{TID}/audio/m/couple_{n}.mp3"},
    }


def ma(key, snake, line):
    return key, {
        "line": line,
        "audio": {"f": f"themes/{TID}/audio/f/{snake}.mp3",
                  "m": f"themes/{TID}/audio/m/{snake}.mp3"},
    }


def char(cid, name, item_key, emoji, role, gender):
    return {
        "id": cid, "name": name, "item": item_key, "emoji": emoji, "role": role,
        "sprite": f"themes/{TID}/chars/{cid}.png", "gender": gender,
    }


THEME = {
    "id": TID,
    "bgm": f"bgm/bgm_{TID}.mp3",
    "title": "솔로 하우스: 첫눈에 들킨 속마음",
    "subtitle": "순정만화로 다시 읽는 겨울 산책 짝짓기 · 소품 연애극 2쪽",
    "accent": "#d15c86",
    "shelf": "💕 연애",
    "preview": True,
    "mode": "match",
    "coverFocus": [50, 30],
    "cover": f"themes/{TID}/cover.jpg",
    "intro": [
        "겨울 아침, 솔로 하우스의 여덟 사람이 눈 내린 산책길로 나섰어요. 여자 넷 하린·서아·유나·채원, 남자 넷 준서·도윤·태오·시온.",
        "하린과 준서는 나란히 걷다가 하나의 목도리를 함께 두르고, 핫팩과 보온 물병을 나눠 쥐었지요. 그런데 바로 뒤에서 누군가 다정하게 웃으며 속삭이고 있었어요.",
        "집으로 돌아온 식탁에는 하트 오므라이스, 커플 머그, 하트 왁스로 봉한 손편지, 그리고 두 장의 약속 티켓이 놓였어요. 누군가 남의 것을 슬쩍 가져가면서 오해가 터지기 시작합니다.",
        "소품을 찾을 때마다 흘러나오는 속마음 한 줄을 모아, 엇갈리는 화살표 사이에서 진짜 마음이 통한 커플을 찾아내세요.",
    ],
    "ending": "식탁의 오해가 풀리고, 하린과 준서는 하나의 목도리를 함께 두른 채 정원으로 걸어 나왔어요. 서아가 가로챈 약속 티켓은 주인인 채원의 손으로 돌아갔고, 도윤의 미끼 쪽지는 바람에 날려 사라졌지요. 태오와 유나는 나란히 머그를 들고 웃었어요. 뒤에서 속삭이며 흔들던 경쟁자 커플 서아와 도윤은 그렇게 깨졌답니다. 하린과 준서가 서로를 안았을 때, 겨울답지 않게 따뜻한 하트가 두 사람 위로 피어올랐어요.",
    "pages": [
        {
            "id": f"{TID}_p1",
            "title": "아침 산책, 겨울 햇살 길",
            "image": f"themes/{TID}/p1.jpg",
            "cleanBg": f"themes/{TID}/p1_bg.jpg",
            "aspect": [1280, 853],
            "hero": {"name": "하린", "cx": 41, "cy": 42},
            "story": [
                "눈이 그친 겨울 아침, 여덟 사람은 눈 덮인 공원 산책길로 나섰어요. 하린과 준서는 어느새 나란히, 발걸음을 맞춰 걷고 있었지요.",
                "하린이 챙겨 온 핫팩을 준서의 손에 쥐여 주고, 두 사람의 목에는 하나의 긴 목도리가 함께 둘러졌어요. 보온 물병도 두 사람 사이를 오가며 김이 모락모락 피어났습니다.",
                "그런데 한 걸음 뒤에서 서아가 다정하게 웃고 있었어요. 앞에서는 '두 분 정말 어울려요' 하면서, 돌아서자마자 도윤과 눈을 맞추고는 무언가를 속삭였지요.",
                "장갑 낀 손이 하린의 코트 주머니에 접힌 쪽지를 슬쩍 밀어 넣었어요. 산책길 곳곳에 숨은 네 가지 소품을 찾아, 누구의 마음이 어디를 향하는지 읽어 보세요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았어요! 이제 집으로 돌아가 식탁에 둘러앉아요.",
            "items": [
                item("scarf", "커플 목도리", 50.0, 45.0, 8.0,
                     "두 사람의 목을 이어 주는, 붉고 크림색 체크무늬 목도리 한가운데를 찾아보세요.",
                     "하린이 밤새 한 코씩 짠 커플 목도리예요. 두 사람의 목에 함께 둘러진 건, 준서가 '같이 두르자'며 먼저 끝을 당겨 준 거였죠. 하린의 마음도 이 목도리처럼 준서 쪽으로 감겨 있었어요.",
                     1),
                item("hot_pack", "하트 핫팩", 42.0, 64.2, 5.2,
                     "하린이 흰 장갑 두 손으로 꼭 쥐고 있는, 하트가 찍힌 분홍색 핫팩을 찾아보세요.",
                     "서아가 '손 시려울 텐데요' 하며 다정하게 내민 핫팩이에요. 받아 든 하린이 바로 준서의 손에도 쥐여 줬지요. 그런데 돌아선 서아의 미소는 어쩐지 조금 서늘해 보였답니다.",
                     1),
                item("water_bottle", "보온 물병", 63.3, 64.8, 6.3,
                     "준서가 한 손에 들어 올린, 로즈골드 뚜껑의 투명 보온 물병을 찾아보세요.",
                     "태오가 새벽부터 따뜻한 유자차를 담아 온 보온 물병이에요. 준서가 한 모금 마시고 하린에게 건넸지요. 아무 말 없이 같은 병을 나눠 마신 두 사람이었습니다.",
                     1),
                item("bait_note", "달콤한 미끼 쪽지", 22.9, 84.3, 4.4,
                     "왼쪽 아래, 장갑 낀 손이 하린의 코트 주머니에 밀어 넣는 접힌 쪽지를 찾아보세요.",
                     "도윤이 하린 몰래 코트 주머니에 넣은 미끼 쪽지예요. '준서가 어젯밤 서아와 오래 이야기했다'고 적혀 있었지요. 이 쪽지는 누구의 소품과도 이어지지 않아요. 짝지으려 하면 톡 튕겨 돌아옵니다.",
                     1),
            ],
            "audio": {"f": f"themes/{TID}/audio/f/p1.mp3", "m": f"themes/{TID}/audio/m/p1.mp3"},
            "congratsAudio": {"f": f"themes/{TID}/audio/f/p1_congrats.mp3", "m": f"themes/{TID}/audio/m/p1_congrats.mp3"},
        },
        {
            "id": f"{TID}_p2",
            "title": "산책 후 식탁, 오해가 터진 순간",
            "image": f"themes/{TID}/p2.jpg",
            "cleanBg": f"themes/{TID}/p2_bg.jpg",
            "aspect": [1280, 853],
            "hero": {"name": "하린", "cx": 17, "cy": 40},
            "story": [
                "집으로 돌아오자 햇살이 드는 식탁에 브런치가 차려졌어요. 새벽부터 하린이 준비한 하트 오므라이스, 나란히 놓인 두 개의 머그, 하트 왁스로 봉한 손편지까지.",
                "그런데 식탁 위에는 서아가 슬쩍 손을 뻗어 자기 쪽으로 끌어당긴 약속 티켓 두 장이 놓여 있었어요. '준서 씨가 주신 거예요.' 그 한마디에 하린의 얼굴이 굳었지요.",
                "준서가 급히 일어서며 설명하려 했지만, 하린은 이미 마음에 금이 간 듯 가슴을 누르고 서 있었어요. 도윤은 그 뒤에 서서 능글맞게 웃기만 하고요.",
                "식탁 위 네 가지 소품을 찾아, 오해 뒤에 숨은 진짜 주인과 마음을 읽어 보세요.",
            ],
            "congrats": "식탁 위 네 가지 소품을 모두 찾았어요! 이제 펼침면과 정원 무대에서 짝을 확인해요.",
            "items": [
                item("heart_omurice", "하트 오므라이스", 27.9, 57.6, 4.6,
                     "식탁 왼쪽 흰 접시 위, 케첩으로 하트를 그린 노란 오므라이스를 찾아보세요.",
                     "하린이 새벽부터 준서를 위해 만든 하트 오므라이스예요. 첫 산책이 끝나면 함께 먹으려고, 하트는 언제나처럼 준서 쪽으로 향해 있었어요.",
                     2),
                item("couple_mug", "커플 머그", 37.2, 54.2, 4.4,
                     "식탁 가운데 나란히 놓인, 별이 그려진 분홍 머그와 달이 그려진 하늘색 머그 한 쌍을 찾아보세요.",
                     "준서가 식탁에 나란히 놓은 커플 머그예요. 별 머그는 하린 자리, 달 머그는 준서 자리. 서아가 아무리 손을 뻗어도 이 머그는 한 치도 움직이지 않았답니다.",
                     2),
                item("hand_letter", "손편지", 37.8, 59.9, 4.0,
                     "식탁 앞 레이스 위, 붉은 하트 왁스로 봉한 크림색 봉투를 찾아보세요.",
                     "시온이 밤새 쓴 손편지예요. 봉투 안쪽에 적힌 이름은 하린이 아니라 유나였어요. 시온의 조용한 시선이 늘 머물던 곳은, 머그 두 개를 닦고 있던 유나였답니다.",
                     2),
                item("date_ticket", "가로챈 약속 티켓", 49.5, 55.7, 3.6,
                     "식탁 오른쪽, 서아의 손끝에 끌려가고 있는 분홍색과 민트색 티켓 두 장을 찾아보세요.",
                     "채원이 여덟 사람 몫으로 예매해 둔 주말 전시회 약속 티켓이에요. 한 장은 준서 옆자리, 한 장은 하린 몫이었는데 서아의 손끝에 슬쩍 끌려가고 있었지요. 가져가지 말아야 할 소품이었어요.",
                     2),
            ],
            "audio": {"f": f"themes/{TID}/audio/f/p2.mp3", "m": f"themes/{TID}/audio/m/p2.mp3"},
            "congratsAudio": {"f": f"themes/{TID}/audio/f/p2_congrats.mp3", "m": f"themes/{TID}/audio/m/p2_congrats.mp3"},
        },
    ],
    "introAudio": {"f": f"themes/{TID}/audio/f/intro.mp3", "m": f"themes/{TID}/audio/m/intro.mp3"},
    "endingAudio": {"f": f"themes/{TID}/audio/f/ending.mp3", "m": f"themes/{TID}/audio/m/ending.mp3"},
    # ---------- 💕 연애 추리(match) ----------
    "matchPairs": [
        pair("scarf_mug", "scarf", "couple_mug",
             "하린의 목도리 → 준서의 커플 머그. 두 사람의 목에 함께 둘러진 목도리처럼, 하린의 마음도 산책길에서부터 준서 쪽으로 감겨 있었어요."),
        pair("hotpack_letter", "hot_pack", "hand_letter",
             "서아의 핫팩 → 시온의 손편지. 앞에서는 준서에게 다정하게 굴던 서아였지만, 핫팩을 건넨 손끝은 시온의 손편지 쪽을 향하고 있었어요."),
        pair("bottle_omurice", "water_bottle", "heart_omurice",
             "태오의 보온 물병 → 유나의 하트 오므라이스. 태오가 건넨 유자차처럼, 유나가 만든 오므라이스도 태오 자리 앞에서 유난히 김이 오래 피어올랐어요."),
    ],
    "matchChars": [
        char("harin", "하린", "scarf", "🧣", "커플 목도리의 주인", "f"),
        char("seoa", "서아", "hot_pack", "♨️", "핫팩을 내민 사람", "f"),
        char("yuna", "유나", "heart_omurice", "🍳", "하트 오므라이스의 주인", "f"),
        char("chaewon", "채원", "date_ticket", "🎟️", "약속 티켓의 주인", "f"),
        char("junseo", "준서", "couple_mug", "☕", "커플 머그의 주인", "m"),
        char("doyoon", "도윤", "bait_note", "📝", "미끼 쪽지의 주인", "m"),
        char("taeoh", "태오", "water_bottle", "💧", "보온 물병의 주인", "m"),
        char("sion", "시온", "hand_letter", "💌", "손편지의 주인", "m"),
    ],
    "matchLinks": [
        link("junseo", "scarf",
             "준서의 커플 머그 → 하린의 목도리. 별 머그를 먼저 꺼내 둔 것도, 산책길에서 목도리 끝을 당겨 준 것도 모두 하린 때문이었어요."),
        link("yuna", "water_bottle",
             "유나의 하트 오므라이스 → 태오의 보온 물병. 오므라이스를 태오 자리 앞에 놓은 건, 그가 건넨 보온 물병의 온도를 잊지 못해서였어요."),
        link("sion", "heart_omurice",
             "시온의 손편지 → 유나의 하트 오므라이스. 밤새 손편지를 쓴 건, 머그 두 개를 나란히 닦던 유나의 옆자리를 차지하고 싶어서였어요."),
        link("doyoon", "hot_pack",
             "도윤의 미끼 쪽지 → 서아의 핫팩. 도윤은 서아 곁에 서고 싶어서 쪽지를 썼지만, 서아의 손은 이미 다른 곳을 향하고 있었어요."),
        link("chaewon", "hand_letter",
             "채원의 약속 티켓 → 시온의 손편지. 티켓 두 장을 예매한 건, 손편지를 쓰던 시온의 옆자리를 비워 두고 싶어서였어요."),
    ],
    "matchCouples": [
        couple(["harin", "junseo"],
               "하린과 준서 — 목도리와 커플 머그. 산책길에서 시작된 두 사람의 마음은 어느 쪽도 흔들리지 않았어요. 뒤에서 속삭이던 오해는 바람에 날아가고, 두 사람은 나란히 서서 서로를 안았어요.", 1),
        couple(["taeoh", "yuna"],
               "태오와 유나 — 보온 물병과 하트 오므라이스. 건넨 유자차처럼 따뜻한 마음이 오가는 두 사람이에요. 식탁 위에서도 나란히 앉아 오래오래 웃었답니다.", 2),
    ],
    "matchAudio": dict([
        ma("p3Intro", "p3_intro",
           "1쪽과 2쪽 펼침면 위에서 소품을 짝지어 보세요. 마음이 통한 소품은 날아가 연결되고, 미끼 쪽지처럼 엇갈린 소품은 톡 튕겨 돌아와요."),
        ma("p3Wrong", "p3_wrong",
           "엇갈렸어요! 그 소품은 서로 향하지 않았어요. 특히 도윤의 미끼 쪽지는 누구와도 이어지지 않아요. 튕겨 돌아왔으니 다시 생각해 보세요."),
        ma("p3Done", "p3_done",
           "세 개의 화살표가 놓였어요! 이제 정원 무대에서 종이 인형들의 마음이 향한 곳을 확인해요."),
        ma("p4Intro", "p4_intro",
           "여자 네 명과 남자 네 명이 정원에 마주 섰어요. 한 사람을 누르고, 마음에 드는 반대편 사람을 누르면 뚜벅뚜벅 걸어가 옆에 서요."),
        ma("p4Wrong", "p4_wrong",
           "아쉽지만 두 사람은 서로를 향하지 않았어요. 그 사람의 마음이 누구를 향했는지 다시 떠올려 보세요."),
    ]),
}


def main():
    with open(CATALOG, encoding="utf-8") as f:
        data = json.load(f)
    for i, t in enumerate(data["themes"]):
        if t.get("id") == TID:
            data["themes"][i] = THEME
            print("갱신:", TID)
            break
    else:
        data["themes"].append(THEME)
        print("추가:", TID, "— 테마", len(data["themes"]), "편")
    kst = timezone(timedelta(hours=9))
    data["updatedAt"] = datetime.now(kst).replace(microsecond=0).isoformat()
    with open(CATALOG, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("updatedAt", data["updatedAt"])


if __name__ == "__main__":
    main()
