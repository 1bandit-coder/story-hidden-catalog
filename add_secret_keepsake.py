#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""새 테마(미공개): 비밀의 애장품: 그림자 뒤의 짝 — 💕 연애 책장 2호.

catalog.json 의 themes 끝에 한 편을 더한다(이미 있으면 내용만 갱신).
그림: themes/secret_keepsake_match/p1.jpg · p2.jpg (1280×853)
BGM: bgm/bgm_secret_keepsake_match.mp3

v2.0.12 — 💕 연애 짝짓기 모드(mode: "match"):
  · matchPairs 4쌍 — 1·2쪽에서 찾은 소품끼리 짝짓기 (3단계)
  · matchPeople 4쌍 — 주인(사람)끼리 짝짓기 (4단계, 뚜벅뚜벅 걸어와 포옹)
  · 엔딩 "네 사람" → "여덟 사람"

    python3 add_secret_keepsake.py
"""
import json
import os
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(ROOT, "catalog.json")
TID = "secret_keepsake_match"


def item(key, name, x, y, r, hint, line):
    return {
        "key": key,
        "name": name,
        "x": x,
        "y": y,
        "r": r,
        "hint": hint,
        "line": line,
        "audio": {"f": f"themes/{TID}/audio/f/p{{P}}_{key}.mp3",
                  "m": f"themes/{TID}/audio/m/p{{P}}_{key}.mp3"},
        "hintAudio": {"f": f"themes/{TID}/audio/f/p{{P}}_{key}_hint.mp3",
                      "m": f"themes/{TID}/audio/m/p{{P}}_{key}_hint.mp3"},
    }


ICONS = {
    "pocket_watch": "🕰️", "pearl_pin": "🌸", "film_camera": "📷", "knit_gloves": "🧤",
    "two_postcards": "💌", "ring_case": "💍", "sparkler": "🎇", "invite_envelope": "✉️",
}


def pin(items, page):
    for it in items:
        it["icon"] = ICONS.get(it["key"], "")
        for field in ("audio", "hintAudio"):
            for v in ("f", "m"):
                it[field][v] = it[field][v].replace("{P}", str(page))
    return items


THEME = {
    "id": TID,
    "bgm": f"bgm/bgm_{TID}.mp3",
    "title": "비밀의 애장품: 그림자 뒤의 짝",
    "subtitle": "이름 대신 소품으로 찾는 비밀 짝짓기 · 2쪽",
    "accent": "#a8587a",
    "shelf": "💕 연애",
    "preview": True,
    "mode": "match",
    # 3단계 — 1·2쪽에서 찾은 소품끼리 짝짓기 (왼쪽 소품 key ↔ 오른쪽 소품 key)
    "matchPairs": [
        {"id": "watch_postcards", "left": "pocket_watch", "right": "two_postcards",
         "line": "회중시계와 두 장의 엽서 — 늘 반 보 뒤에서 걸음을 맞춰 주던 사람과, 먼저 엽서를 보내고 있던 사람이었어요."},
        {"id": "pearl_ring", "left": "pearl_pin", "right": "ring_case",
         "line": "진주 머리핀과 반지 케이스 — 할머니의 첫 만남을 이어받은 사람과, 빈 케이스를 채우러 온 사람이었어요."},
        {"id": "camera_invite", "left": "film_camera", "right": "invite_envelope",
         "line": "필름 카메라와 초대장 봉투 — 첫 장면을 찍고 싶던 사람과, 첫 초대장을 뜯지 않고 기다린 사람이었어요."},
        {"id": "gloves_sparkler", "left": "knit_gloves", "right": "sparkler",
         "line": "손뜨개 장갑과 불꽃놀이 폭죽 — 손 시린 사람을 위해 장갑을 뜬 사람과, 폭죽을 챙겨 온 사람이었어요."},
    ],
    # 4단계 — 가면을 쓴 주인(사람)끼리 짝짓기 (맞으면 바닥 높이 y 를 고정한 채 좌우로만 걸어와 나란히 선다)
    "matchPeople": [
        {"id": "watch_postcards",
         "left": {"name": "회중시계의 주인", "emoji": "🕰️"},
         "right": {"name": "두 장의 엽서의 주인", "emoji": "💌"},
         "line": "회중시계의 주인 💗 두 장의 엽서의 주인 — 반 보 뒤에서 걸음을 맞춰 주던 두 사람이 만났어요."},
        {"id": "pearl_ring",
         "left": {"name": "진주 머리핀의 주인", "emoji": "🌸"},
         "right": {"name": "반지 케이스의 주인", "emoji": "💍"},
         "line": "진주 머리핀의 주인 💗 반지 케이스의 주인 — 빈 케이스에 반지가 들어갈 시간이에요."},
        {"id": "camera_invite",
         "left": {"name": "필름 카메라의 주인", "emoji": "📷"},
         "right": {"name": "초대장 봉투의 주인", "emoji": "✉️"},
         "line": "필름 카메라의 주인 💗 초대장 봉투의 주인 — 이제 첫 장면을 찍을 준비가 됐어요."},
        {"id": "gloves_sparkler",
         "left": {"name": "손뜨개 장갑의 주인", "emoji": "🧤"},
         "right": {"name": "불꽃놀이 폭죽의 주인", "emoji": "🎇"},
         "line": "손뜨개 장갑의 주인 💗 불꽃놀이 폭죽의 주인 — 마주 보자 불꽃이 유난히 크게 터졌어요."},
    ],
    "coverFocus": [50, 55],
    "cover": f"themes/{TID}/p2.jpg",
    "intro": [
        "종이 팝업북이 활짝 펼쳐진 밤, 네 사람이 가면을 쓴 채 테이블 앞에 모였어요. 이름표는 모두 뒤집혀 있고, 각자의 자리에는 애장품 하나씩만 놓여 있지요.",
        "규칙은 단 하나예요. 이름을 말하지 않기. 대신 자기 물건에 속마음 한 줄만 붙여 둡니다. 은빛 회중시계, 진주 머리핀, 낡은 필름 카메라, 손뜨개 장갑.",
        "누가 누구를 신경 쓰는지는 오직 그 소품과 한 줄에만 적혀 있어요. 첫 장의 블라인드 테이블에서 단서를 모으고, 마지막 장의 별빛 정원에서 가면이 벗겨지는 순간을 맞이해요.",
    ],
    "ending": "별빛 정원에서 여덟 사람이 가면을 벗었어요. 회중시계와 두 장의 엽서, 진주 머리핀과 반지 케이스, 필름 카메라와 초대장 봉투, 그리고 장갑과 폭죽. 팝업북이 천천히 닫히는 동안, 종이 아치는 마지막 불꽃을 오래오래 기억하고 있었답니다.",
    "pages": [
        {
            "id": f"{TID}_p1",
            "title": "블라인드 애장품 테이블",
            "image": f"themes/{TID}/p1.jpg",
            "aspect": [1280, 853],
            "hero": {"name": "회중시계의 주인", "cx": 34, "cy": 47},
            "story": [
                "팝업북 첫 장이 겹겹이 일어서며 작은 무대가 되었어요. 앞쪽 계단, 가운데의 분홍 벨벳 테이블, 뒤쪽의 종이 커튼까지 — 책장을 넘기자 종이가 입체로 살아났습니다.",
                "테이블 위에는 주인이 누구인지 모를 네 가지 애장품이 가지런히 놓여 있어요. 은빛 회중시계, 진주 머리핀, 낡은 필름 카메라, 손뜨개 장갑.",
                "이름표는 전부 뒤집혀 있고, 소품마다 작은 종이 한 장이 붙어 있어요. 그 위에는 이름 대신 속마음 한 줄이 적혀 있지요.",
                "촛불이 흔들릴 때마다 종이 그림자가 살짝 움직여요. 그림자 뒤에 숨은 짝을, 네 가지 소품부터 찾아 읽어 보세요.",
            ],
            "congrats": "네 가지 애장품을 모두 찾았어요! 이제 테이블의 촛불을 끄고, 별빛 정원으로 넘어가요.",
            "items": pin([
                item("pocket_watch", "은빛 회중시계", 34.0, 47.5, 6.2,
                     "테이블 왼쪽, 뚜껑이 열린 채 은빛으로 빛나는 회중시계를 찾아보세요. 줄이 테이블 아래로 길게 늘어져 있어요.",
                     "이 시계의 주인은 늘 상대보다 반 보 뒤에서 걷는 사람이에요. 약속 시간을 맞추려는 게 아니라, 걸음을 맞추려고 시계를 차고 나왔다고 해요. 그렇다면 짝은, 두 장의 엽서를 아직 버리지 못한 사람일까요?"),
                item("pearl_pin", "진주 머리핀", 44.5, 48.5, 4.8,
                     "테이블 가운데 왼쪽, 분홍 쿠션 위에 비스듬히 놓인 진주 머리핀을 찾아보세요.",
                     "머리핀은 백 년도 더 된 것인데, 주인은 '할머니가 처음 만난 날 꽂고 나오셨던 거예요'라고 적어 두었어요. 짝은 아마, 반지 케이스를 들고 왔지만 아직 반지가 없는 사람이겠지요?"),
                item("film_camera", "낡은 필름 카메라", 55.0, 44.5, 6.5,
                     "테이블 가운데, 가죽 몸체에 은색 렌즈가 달린 낡은 카메라를 찾아보세요.",
                     "카메라 안에는 필름이 없었어요. 주인은 '찍고 싶은 사람이 생기면 그때 필름을 넣으려고요'라고 써 붙였어요. 짝은, 초대장 봉투를 아직 뜯지 않은 사람 아닐까요?"),
                item("knit_gloves", "손뜨개 장갑", 67.0, 50.5, 7.5,
                     "테이블 오른쪽, 손가락이 다섯 개 달린 크림색 털장갑 한 켤레를 찾아보세요.",
                     "장갑은 한 켤레인데 손등 코가 조금 성글어요. 처음 뜬 사람의 손이니까요. '손 시린 사람이 있으면 이걸 드리려고요'라는 한 줄이 붙어 있었어요. 짝은, 불꽃놀이 폭죽을 몰래 챙겨 온 사람일까요?"),
            ], 1),
        },
        {
            "id": f"{TID}_p2",
            "title": "가면을 벗는 최종 매칭의 밤",
            "image": f"themes/{TID}/p2.jpg",
            "aspect": [1280, 853],
            "hero": {"name": "가면을 벗는 밤", "cx": 50, "cy": 40},
            "story": [
                "두 번째 장이 넘어가자 팝업북이 완전히 활짝 펼쳐졌어요. 종이 나무가 별을 이고 일어서고, 장미 아치에 불이 하나씩 켜졌습니다.",
                "별빛 정원 무대 위에 초대장이 놓이고, 두 장의 엽서가 나란히 섰어요. 반지 케이스는 활짝 열린 채였고, 한쪽에서는 불꽃놀이 폭죽이 타고 있었지요.",
                "사회자가 말했어요. '이제 이름을 말해도 좋습니다.' 그런데 아무도 이름을 말하지 않았어요. 대신 각자 자기 소품 쪽으로 한 걸음씩 걸어갔어요.",
                "가면이 벗겨지는 순간, 그림자 뒤에 숨어 있던 짝이 모습을 드러냅니다.",
            ],
            "congrats": "여덟 가지 애장품을 모두 찾았어요! 이제 가면을 벗고, 별빛 아래에서 짝을 확인해요.",
            "items": pin([
                item("two_postcards", "나란히 놓인 두 장의 엽서", 33.0, 64.5, 8.6,
                     "왼쪽 종이 계단 위, 하얀 엽서 두 장이 나란히 기대어 서 있어요.",
                     "한 장은 삼 년 전, 한 장은 올해 것이었어요. 보낸 사람이 같은 사람이라 버릴 수가 없었다고 해요. 걸음을 맞춰 주던 그 사람이, 사실은 먼저 엽서를 보내고 있었던 거예요."),
                item("ring_case", "짝을 찾은 반지 케이스", 57.2, 71.5, 5.2,
                     "무대 앞 가운데, 뚜껑이 열린 채 반지가 반짝이는 작은 케이스를 찾아보세요.",
                     "빈 케이스로 왔던 사람이 밤이 끝나기 전에 반지를 받았어요. 진주 머리핀을 꽂은 사람이 케이스를 열어 보이며 '여기, 이제 넣어도 될까요' 하고 물었거든요."),
                item("sparkler", "불꽃놀이 폭죽", 69.3, 62.5, 6.8,
                     "오른쪽 계단, 작은 종이컵에 꽂혀 금빛 불꽃을 뿜는 폭죽을 찾아보세요.",
                     "아무도 시키지 않았는데, 손 시린 사람을 위해 폭죽을 챙겨 온 사람이 있었어요. 장갑을 뜬 사람과 폭죽을 든 사람이 마주 보았을 때, 불꽃이 유난히 크게 터졌답니다."),
                item("invite_envelope", "초대장 봉투", 55.4, 56.5, 5.5,
                     "무대 가운데, 붉은 왁스 도장이 찍힌 크림색 봉투를 찾아보세요.",
                     "봉투는 아직 뜯지 않은 채였어요. '첫 초대장이라서요.' 필름을 비워 온 사람이 이 봉투를 보고 웃었어요. 이제 첫 장면을 찍을 준비가 된 거죠."),
            ], 2),
        },
    ],
    "introAudio": {"f": f"themes/{TID}/audio/f/intro.mp3", "m": f"themes/{TID}/audio/m/intro.mp3"},
    "endingAudio": {"f": f"themes/{TID}/audio/f/ending.mp3", "m": f"themes/{TID}/audio/m/ending.mp3"},
}


def main():
    with open(CATALOG, encoding="utf-8") as f:
        data = json.load(f)
    for i, t in enumerate(data["themes"]):
        if t.get("id") == TID:
            # 관리자 앱에서 저장한 핀 좌표(x·y·r)는 그대로 둔다(스크립트의 기본값으로 덮지 않는다).
            old = {it.get("key"): it for pg in (t.get("pages") or []) for it in (pg.get("items") or []) if isinstance(it, dict)}
            for pg in THEME["pages"]:
                for it in pg["items"]:
                    o = old.get(it["key"])
                    if o:
                        for c in ("x", "y", "r"):
                            if c in o:
                                it[c] = o[c]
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
