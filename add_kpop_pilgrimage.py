#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""catalog.json 끝에 '별빛 서울, 케이팝 성지순례'(kpop_pilgrimage) 가편 테마를 넣는다.

    python3 add_kpop_pilgrimage.py
"""
import datetime
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
P = ROOT / "catalog.json"
TID = "kpop_pilgrimage"


def item(key, name, x, y, r, hint, line):
    return {"key": key, "name": name, "x": x, "y": y, "r": r, "hint": hint, "line": line}


THEME = {
    "id": TID,
    "bgm": "bgm/bgm_kpop_pilgrimage.mp3",
    "title": "별빛 서울, 케이팝 성지순례",
    "subtitle": "남산타워와 잠실주경기장, 화면 너머 꿈꾸던 그 무대",
    "accent": "#5b3fa8",
    "shelf": "☕ 트렌드·일상",
    "preview": True,
    "cover": "themes/kpop_pilgrimage/p1.jpg",
    "coverFocus": [50, 45],
    "intro": [
        "남산 꼭대기의 N서울타워와 잠실종합운동장. 텔레비전과 사진으로만 보던 서울의 두 무대를 함께 걸어 보는 성지순례입니다.",
        "직접 가 보지 못해도 괜찮아요. 커다란 하트 자물쇠, 보랏빛 응원봉 물결, 황금 마이크까지 — 화면 속에서 궁금했던 것들을 하나씩 찾아 나서요.",
        "1쪽 남산타워 별빛 테라스와 2쪽 잠실 주경기장의 별빛 무대, 모두 여덟 가지 소품이 숨어 있어요.",
    ],
    "ending": "응원봉이 꺼진 자리에도 별빛은 남아 있었어요. 남산의 자물쇠는 오늘도 같은 약속을 잠그고, 잠실의 노래는 다음 무대를 기다립니다. 언젠가 그 자리에 서게 되는 날, 이 그림을 다시 펼쳐 보세요.",
    "pages": [
        {
            "id": TID + "_p1",
            "title": "남산타워 별빛 테라스",
            "image": "themes/kpop_pilgrimage/p1.jpg",
            "aspect": [1280, 853],
            "story": [
                "해가 지면 서울은 별을 하나씩 켜요. 남산 꼭대기의 N서울타워도 창문에 불을 밝히고, 그 아래로 도시의 불빛이 강을 따라 길게 흘러갑니다.",
                "테라스 난간에는 오늘도 누군가의 약속이 걸려 있어요. 하트 모양 자물쇠가 빨간 열쇠를 꽂은 채 철컥, 잠겨 있습니다.",
                "파란 망원경은 서울을 가장 멀리 보는 눈이고, 난간 기둥에 기대 둔 보랏빛 응원봉은 아직 꺼지지 않은 노래의 불씨예요. 처마 끝 청사초롱은 옛 서울의 밤을 환하게 밝히고요.",
                "이 밤의 테라스에도 네 가지 소품이 숨어 있어요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았어요! 이제 잠실운동장으로 가서, 별빛 무대를 만나 볼까요?",
            "items": [
                item(
                    "lightstick", "보랏빛 응원봉", 58.2, 66.8, 5.0,
                    "난간 기둥에 기대어 보랏빛으로 빛나는, 둥근 공 모양 손전등을 찾아보세요.",
                    "응원봉 하나는 작지만, 수만 개가 모이면 밤하늘보다 밝아져요. 이건 누군가 공연이 끝나고도 끄지 못해 남겨 둔 불빛이에요.",
                ),
                item(
                    "telescope", "전망대 망원경", 28.6, 54.5, 8.0,
                    "파란 통과 은색 받침대가 눈에 띄는, 도시를 향해 비스듬히 누운 긴 망원경을 찾아보세요.",
                    "이 망원경에 눈을 대면 저 아래 우리 집 불빛도 찾을 수 있어요. 서울은 생각보다 가까운 곳에 있답니다.",
                ),
                item(
                    "love_lock", "하트 자물쇠", 18.2, 87.5, 5.5,
                    "난간 아래쪽, 작은 자물쇠 떼 사이에서 유난히 크고 빨간 하트 모양 자물쇠를 찾아보세요.",
                    "자물쇠에 열쇠를 꽂아 잠그고, 열쇠는 저 아래 서울로 던졌대요. 두 사람만 아는 약속은 그래서 다시 열 수 없어요.",
                ),
                item(
                    "cheongsachorong", "청사초롱", 92.2, 39.9, 6.0,
                    "오른쪽 처마 끝에서 위는 붉고 아래는 파란 천 등갓에 긴 술이 달린 등불을 찾아보세요.",
                    "옛날 밤길을 밝히던 청사초롱이에요. 붉은 빛은 해를, 푸른 빛은 달을 닮았다고 해서 두 겹으로 만들었지요.",
                ),
            ],
        },
        {
            "id": TID + "_p2",
            "title": "잠실 주경기장의 별빛 무대",
            "image": "themes/kpop_pilgrimage/p2.jpg",
            "aspect": [1280, 853],
            "story": [
                "잠실종합운동장 주경기장에 문이 열리면, 관중석은 금세 보랏빛 바다가 돼요. 수만 개의 응원봉이 파도처럼 흔들리고, 함성이 하늘까지 올라갑니다.",
                "무대 한가운데에는 황금 마이크가 우뚝 서 있어요. 노래가 시작되는 순간, 스포트라이트가 그 위로 쏟아집니다.",
                "무대 왼쪽에는 빨간 일렉트로 기타가, 오른쪽에는 검은 신시사이저가 나란히 앉아 있고, 머리 위에서는 커다란 별 모양 배너가 반짝입니다. 별가루가 눈처럼 내려오지요.",
                "꿈꾸던 이 무대에도 네 가지 소품이 숨어 있어요.",
            ],
            "congrats": "여덟 가지 소품을 모두 찾았어요! 박수 소리가 멈춘 뒤에도 이 별빛은 오래 남을 거예요.",
            "items": [
                item(
                    "golden_mic", "황금 마이크", 49.0, 63.3, 4.2,
                    "무대 한가운데, 금빛 스탠드 위에 세워진 금색 마이크를 찾아보세요.",
                    "이 마이크 하나에 수만 명의 목소리가 얹혀요. 노래가 끝나면 마이크가 먼저 조용해지고, 그다음에야 관중석이 잠깐 숨을 고릅니다.",
                ),
                item(
                    "electric_guitar", "빨간 일렉트로 기타", 31.0, 70.6, 5.5,
                    "무대 왼쪽, 검은 앰프에 기대어 서 있는 빨간 기타를 찾아보세요.",
                    "첫 줄이 튕기는 순간, 관중석의 응원봉이 한꺼번에 하늘로 올라가요. 기타 소리는 이 경기장에서 제일 먼저 울리는 신호예요.",
                ),
                item(
                    "synth", "검은 신시사이저", 65.0, 65.4, 6.2,
                    "무대 오른쪽, X자 받침 위에 길게 누운 검은 건반 악기를 찾아보세요.",
                    "신시사이저는 밤하늘의 별 소리를 흉내 낼 수 있어요. 반짝이는 소리는 대부분 이 검은 건반에서 시작된대요.",
                ),
                item(
                    "star_banner", "별 모양 배너", 50.1, 29.5, 11.0,
                    "무대 머리 위, 하늘을 가득 채운 커다란 별 모양 천을 찾아보세요.",
                    "이 별은 공연이 시작될 때마다 위에서 천천히 내려와요. 관중석의 별빛과 부딪히면, 경기장 전체가 하나의 밤하늘처럼 보입니다.",
                ),
            ],
        },
    ],
}


def main():
    d = json.loads(P.read_text(encoding="utf-8"))
    ids = [t.get("id") for t in d.get("themes", [])]
    if TID in ids:
        d["themes"][ids.index(TID)] = THEME
    else:
        d["themes"].append(THEME)
    shelves = d.setdefault("shelves", [])
    if THEME["shelf"] not in shelves:
        shelves.append(THEME["shelf"])
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    d["updatedAt"] = now.replace(second=0, microsecond=0).isoformat()
    P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("themes", len(d["themes"]), "updatedAt", d["updatedAt"])


if __name__ == "__main__":
    main()
