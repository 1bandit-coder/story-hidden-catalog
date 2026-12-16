#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《아폴로 13호: 기적의 귀환 다큐》 테마를 catalog.json 에 넣는다.

    python3 add_apollo_13.py --check   # 좌표 검증 이미지만 만든다(catalog.json 은 건드리지 않음)
    python3 add_apollo_13.py --apply   # catalog.json 에 테마를 넣는다(이미 있으면 교체)

그림: themes/apollo_13/p1.jpg · p1_clean.jpg · p2.jpg · p2_clean.jpg (제미나이 4장, 1280×853)
BGM·성우는 이 스크립트와 별개로 bgm/bgm_apollo_13.mp3 · make_audio.py 로 만든다.
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(ROOT, "catalog.json")
TID = "apollo_13"
SHELF = "🚀 인류의 도전"

PAGES = [
    {
        "id": "apollo_13_p1",
        "title": "제1쪽 · 휴스턴, 문제가 생겼습니다",
        "image": "themes/apollo_13/p1.jpg",
        "cleanBg": "themes/apollo_13/p1_clean.jpg",
        "hero": {"name": "짐 러벨 선장", "cx": 36, "cy": 40},
        "story": [
            "1970년 4월 13일 밤, 아폴로 13호는 지구에서 33만 킬로미터, 달 궤도에 거의 다다른 지점에 있었습니다. 관제실의 요청에 짐 러벨 선장이 산소 탱크의 교반 팬을 돌린 순간, 탱크 하나가 폭발했습니다.",
            "'휴스턴, 문제가 생겼습니다.' 잭 스위거트의 그 한마디로 달 착륙은 끝났습니다. 달 착륙선 아쿠아리어스가 구조선이 되고, 목표는 세 사람을 지구로 데려오는 일 하나로 바뀌었습니다.",
            "전기를 아끼려 계기판을 끄고, 컴퓨터 대신 손으로 궤도를 계산하고, 이산화탄소를 걸러 줄 여과기를 테이프와 비닐로 이어 붙였습니다. 섭씨 3도까지 떨어진 선실에서 남은 87시간의 사투가 시작됩니다.",
            "선실에 남은 소품 네 가지를 찾아, 그 밤의 손길을 따라가 보세요.",
        ],
        "congrats": "첫 쪽 클리어! 테이프와 여과기, 수첩과 아쿠아리어스 — 세 사람을 지구로 데려온 것은 거창한 장비가 아니라 이 작은 손끝이었습니다. 이제 바다 위 귀환 장면으로 넘어가 볼까요?",
        "items": [
            {
                "key": "tape",
                "name": "덕트 테이프",
                "x": 21.6,
                "y": 80.8,
                "r": 8.6,
                "hint": "왼쪽 아래, 은색 롤이 넓게 감긴 테이프를 찾아보세요.",
                "line": "관제사들이 라디오로 불러 준 것은 '사각 여과기를 둥근 구멍에 끼워 넣는 방법'이었습니다. 승무원들은 비닐과 판지, 그리고 이 은색 테이프로 그 방법을 그대로 만들어 냈습니다.",
            },
            {
                "key": "filter",
                "name": "사각 이산화탄소 여과기",
                "x": 83.9,
                "y": 80.0,
                "r": 8.2,
                "hint": "오른쪽 아래, 격자 창이 뚫린 네모난 금속 상자를 찾아보세요.",
                "line": "사령선과 착륙선은 여과기의 모양이 서로 달랐습니다. 두 사람 몫 산소로 세 사람이 숨을 쉬자 이산화탄소가 차올랐고, 승무원들은 양말과 비닐봉지까지 동원해 이 여과기를 급조해 끼워 넣었습니다.",
            },
            {
                "key": "aquarius",
                "name": "달 착륙선 아쿠아리어스",
                "x": 64.1,
                "y": 27.6,
                "r": 5.0,
                "hint": "중앙 둥근 창문 너머로, 다리 달린 작은 우주선이 보입니다.",
                "line": "착륙선 아쿠아리어스는 달에 내리지 못했습니다. 대신 폭발로 얼어붙은 사령선을 떠나 세 사람이 옮겨 탄 구명정이 되어, 지구로 돌아오는 내내 그들의 집이 되어 주었습니다.",
            },
            {
                "key": "log",
                "name": "수동 계산 비행 일지",
                "x": 18.7,
                "y": 60.3,
                "r": 7.5,
                "hint": "왼쪽 선반 위, 활짝 펼쳐진 손글씨 수첩을 찾아보세요.",
                "line": "컴퓨터를 켜 두면 전기가 바닥났습니다. 그래서 궤도 계산은 손으로 했습니다. 관제사가 불러 주는 숫자를 받아 적고, 승무원이 계산자를 돌려 착수 지점을 다시 계산했습니다.",
            },
        ],
    },
    {
        "id": "apollo_13_p2",
        "title": "제2쪽 · 태평양, 기적의 착수",
        "image": "themes/apollo_13/p2.jpg",
        "cleanBg": "themes/apollo_13/p2_clean.jpg",
        "hero": {"name": "귀환 사령선 오디세이", "cx": 48, "cy": 70},
        "story": [
            "4월 17일, 사흘 반을 우주에서 버틴 오디세이가 지구 대기권으로 들어옵니다. 진입 각도가 조금만 어긋나도 튕겨 나가거나 타 버리는, 다시는 없는 기회였습니다.",
            "통신 두절 4분. 관제실은 숨을 죽였고, 구름을 뚫고 오렌지색 낙하산 세 개가 펼쳐졌습니다.",
            "태평양 한가운데, 캡슐이 파도를 가르고 떠올랐습니다. 하늘에는 구조 헬기가 내려오고, 곁에는 구명 뗏목이 내려앉았습니다.",
            "바다 위 귀환의 소품 네 가지를 찾아, 87시간의 마지막 장면을 완성해 보세요.",
        ],
        "congrats": "두 쪽 모두 클리어! 낙하산과 캡슐, 헬기와 뗏목 — 1970년 4월 17일, 세 사람은 모두 살아 돌아왔습니다. 완독 화면에서 그 마지막 문장을 들어 보세요.",
        "items": [
            {
                "key": "parachute",
                "name": "오렌지색 3연 낙하산",
                "x": 35.7,
                "y": 25.9,
                "r": 13.0,
                "hint": "왼쪽 위 하늘, 주황색과 흰색 줄무늬 우산 세 개를 찾아보세요.",
                "line": "주 낙하산 세 개는 고도 3킬로미터에서 펼쳐졌습니다. 관제실 화면에 '주 낙하산 전개'가 뜨자, 4분 동안 숨을 죽이고 있던 사람들이 그제야 박수를 쳤습니다.",
            },
            {
                "key": "capsule",
                "name": "귀환 사령선 오디세이",
                "x": 47.5,
                "y": 70.0,
                "r": 9.0,
                "hint": "중앙 바다, 파도를 가르며 떠오른 원뿔형 캡슐을 찾아보세요.",
                "line": "오디세이는 대기권에서 수천 도의 열을 받아 검게 그을렸습니다. 그래도 그 안에 누운 세 사람은 모두 무사했습니다.",
            },
            {
                "key": "helicopter",
                "name": "해군 구조 헬기",
                "x": 75.7,
                "y": 27.9,
                "r": 10.0,
                "hint": "오른쪽 위 하늘, 회전 날개를 단 회색 헬기를 찾아보세요.",
                "line": "구조 함정 USS 이오지마에서 출발한 헬기가 캡슐 위를 맴돌며 구명 뗏목과 잠수부를 내려 주었습니다. 뗏목에 오른 세 사람은 곧 헬기에 매달려 배 위로 옮겨졌습니다.",
            },
            {
                "key": "raft",
                "name": "해상 구명 뗏목",
                "x": 21.8,
                "y": 70.4,
                "r": 7.0,
                "hint": "왼쪽 아래 파도 위, 주황색 튜브 모양 뗏목을 찾아보세요.",
                "line": "바다에 내려앉은 승무원들에게 그 주황색 뗏목은 가장 반가운 배였습니다. 세 사람은 뗏목 위에서 구조 헬기를 올려다보며 손을 흔들었습니다.",
            },
        ],
    },
]

THEME = {
    "id": TID,
    "bgm": "bgm/bgm_apollo_13.mp3",
    "title": "아폴로 13호: 기적의 귀환 다큐",
    "subtitle": "달을 향해 떠난 배가, 87시간 만에 지구로 돌아온 실화",
    "accent": "#14243f",
    "shelf": SHELF,
    "preview": True,
    "cover": "themes/apollo_13/p2.jpg",
    "coverFocus": [50, 45],
    "intro": [
        "1970년 4월 11일, 아폴로 13호가 달을 향해 떠났습니다. 아폴로 11호의 첫 달 착륙에서 아홉 달 뒤, 인류의 세 번째 유인 달 착륙 임무였습니다.",
        "이틀 뒤 밤, 산소 탱크가 폭발했습니다. '휴스턴, 문제가 생겼습니다' — 달 착륙은 취소되고, 목표는 세 사람을 지구로 데려오는 일 하나로 바뀌었습니다.",
        "얼어붙은 사령선을 떠나 달 착륙선 아쿠아리어스로 옮겨 타고, 덕트 테이프와 비닐로 이산화탄소 여과기를 급조하며 남은 87시간을 버텼습니다.",
        "우주선 안의 사투와 태평양 착수, 두 장면에 남은 실제 소품 여덟 가지를 찾아보세요.",
    ],
    "ending": "1970년 4월 17일, 오디세이는 태평양에 무사히 내려앉았습니다. 세 사람 모두 살아 돌아왔고, NASA는 이 임무를 '성공한 실패'라 불렀습니다. 달에 닿지 못한 배는 대신 인류에게 가장 값진 귀환을 보여 주었습니다. 별을 향한 다음 도전도 이어집니다 — 화물을 궤도로 실어 나르는 《우주화물 배송작전》과, 붉은 행성에 첫 기지를 세우는 《화성기지구축작전》에서 그 여정을 직접 이어 가 보세요.",
    "pages": PAGES,
}


def apply():
    with open(CATALOG, encoding="utf-8") as f:
        data = json.load(f)
    themes = [t for t in data["themes"] if t.get("id") != TID]
    themes.append(THEME)
    data["themes"] = themes
    shelves = data.get("shelves") or []
    if SHELF not in shelves:
        shelves.append(SHELF)
    data["shelves"] = shelves
    data["updatedAt"] = "2026-12-17T06:30:00+09:00"
    with open(CATALOG, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("catalog.json 에 %s 추가 (%d편)" % (TID, len(themes)))


def check(out_path):
    from PIL import Image, ImageDraw, ImageFont

    imgs = []
    for page in PAGES:
        im = Image.open(os.path.join(ROOT, page["image"])).convert("RGB")
        W, H = im.size
        d = ImageDraw.Draw(im)
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
        except Exception:  # noqa: BLE001
            font = ImageFont.load_default()
        for it in page["items"]:
            cx = it["x"] / 100.0 * W
            cy = it["y"] / 100.0 * H
            r = it["r"] / 100.0 * W
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 0, 0), width=3)
            d.line([cx - 8, cy, cx + 8, cy], fill=(255, 0, 0), width=2)
            d.line([cx, cy - 8, cx, cy + 8], fill=(255, 0, 0), width=2)
            tx, ty = cx - r, max(4, cy - r - 26)
            tw = d.textlength(it["name"], font=font)
            d.rectangle([tx - 3, ty - 3, tx + tw + 5, ty + 24], fill=(0, 0, 0))
            d.text((tx, ty), it["name"], fill=(255, 235, 80), font=font)
        imgs.append(im)

    pad = 16
    wtot = max(i.width for i in imgs)
    htot = sum(i.height for i in imgs) + pad * (len(imgs) - 1)
    canvas = Image.new("RGB", (wtot, htot), (24, 24, 28))
    y = 0
    for i in imgs:
        canvas.paste(i, (0, y))
        y += i.height + pad
    canvas.save(out_path, "JPEG", quality=92, optimize=True)
    print("검증 이미지:", out_path, canvas.size)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--out", default=os.path.join("/workspace", "downloads", "apollo_13_coords_check.jpg"))
    a = ap.parse_args()
    if a.check or not a.apply:
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        check(a.out)
    if a.apply:
        apply()
