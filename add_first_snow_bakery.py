#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""☕ 트렌드·일상 3호 《새벽 첫눈과 골목 작은 빵집》 미공개(preview) 테마를 catalog.json 에 넣는다.

  python3 add_first_snow_bakery.py          # catalog.json 끝에 추가(이미 있으면 건너뜀)
  python3 add_first_snow_bakery.py --force  # 있으면 내용을 이 파일 값으로 덮어씀

· [헌법] 캐구 — 기존 테마·판본과 겹치지 않는 100% 독창적 수채화 삽화, 글자·로고 0건
  (첫눈 내리는 토요일 새벽 5시 반의 골목 빵집 외관 + 김이 오르는 빵집 안쪽 오븐·진열대)
· "preview": true (스찾 관리자 검수용 — 공개 전)
· shelf: "☕ 트렌드·일상" (3호)
· 그림 : themes/first_snow_bakery/p1.jpg ~ p2.jpg (1280×853, 2쪽 · 소품 10개, 5+5)
· 소품 원(r): 2027-01-02 확정 '소품 전체 감싸기' 철칙 — 실제 바운딩 박스에 외접하는 원(여유 포함)
· BGM  : bgm/bgm_first_snow_bakery.mp3 (music CLI 자체 창작 · 펠트 피아노·첼레스타·현악기·어쿠스틱 기타,
         첫눈 내리는 새벽 빵집의 따뜻한 왈츠 · 60.000초 · 모노 44.1kHz 96kbps · 페이드 인/아웃 · -19.5 LUFS)
· 성우 음원은 add 후 `python3 make_audio.py --theme first_snow_bakery`
· catalog.json 은 GitHub Contents API 1MB 한도 방어를 위해 **minify(separators=(',',':'))** 로 저장한다.
"""
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"

TID = "first_snow_bakery"
SHELF = "☕ 트렌드·일상"
AUDIO = "themes/%s/audio" % TID


def aud(name, voice=None):
    if voice:
        return "%s/%s/%s.mp3" % (AUDIO, voice, name)
    return {"f": "%s/f/%s.mp3" % (AUDIO, name), "m": "%s/m/%s.mp3" % (AUDIO, name)}


def item(key, name, x, y, r, hint, line, pi):
    return {
        "key": key,
        "name": name,
        "x": x,
        "y": y,
        "r": r,
        "hint": hint,
        "line": line,
        "audio": aud("p%d_%s" % (pi, key)),
        "hintAudio": aud("p%d_%s_hint" % (pi, key)),
    }


THEME = {
    "id": TID,
    "creator": "비서",
    "bgm": "bgm/bgm_%s.mp3" % TID,
    "title": "새벽 첫눈과 골목 작은 빵집",
    "subtitle": "오전 5시 반, 첫눈 내리는 골목 빵집의 노란 불빛 · 숨은 소품 열 가지",
    "accent": "#c97b3c",
    "shelf": SHELF,
    "preview": True,
    "cover": "themes/%s/p1.jpg" % TID,
    "coverFocus": [44, 50],
    "intro": [
        "토요일 오전 다섯 시 반, 이번 겨울 첫눈이 골목 위로 소복소복 내려앉았어요. 아직 깜깜한 골목 끝, 작은 빵집 하나만 노란 불을 켜고 문을 열 준비를 하고 있지요.",
        "눈을 한가득 인 나무 간판 아래 빨간 목도리 눈사람이 빼꼼 고개를 내밀고, 문 옆 놋쇠 종은 딸랑 울릴 날을 기다려요. 창가에는 따뜻한 우유병이 놓이고, 문가에는 작은 빗자루와 밀가루 자루가 나란히 서 있습니다.",
        "문을 열고 들어가면 갓 구운 빵 냄새와 함께 커다란 벽돌 오븐의 불빛이 반겨요. 나무 저울, 구리 주전자, 보송보송 부풀어 오른 반죽 볼까지 — 오늘 아침 빵집의 소박한 보물들이 숨어 있답니다.",
        "1쪽 눈 내리는 골목 빵집 밖, 2쪽 김이 모락모락 오르는 빵집 안. 열 가지 숨은 소품을 찾아, 포근한 토요일 아침을 함께 시작해 볼까요?",
    ],
    "ending": "빵집 문 위에서 놋쇠 종이 딸랑 울리고, 첫눈은 골목 위로 계속 소복소복 내려앉았어요. 안에서는 갓 구운 식빵과 크루아상 냄새가 가득 퍼지고, 오븐 위 구리 주전자는 아직도 하얀 김을 뿜고 있지요. 누군가의 토요일 아침은 이렇게 시작되었답니다. 따뜻한 불빛 한 자락, 갓 구운 빵 한 조각처럼, 오늘 하루도 이렇게 포근하게 시작해 보세요.",
    "pages": [
        {
            "id": TID + "_p1",
            "title": "제1쪽 · 오전 5시 반, 첫눈 내리는 골목 빵집",
            "image": "themes/%s/p1.jpg" % TID,
            "aspect": [1280, 853],
            "story": [
                "토요일 오전 다섯 시 반, 이번 겨울 첫눈이 조용히 내리기 시작했어요. 골목은 아직 파란 새벽빛인데, 빵집 쇼윈도와 문틈으로 노란 불빛만 따뜻하게 새어 나옵니다.",
                "눈을 한가득 인 나무 간판 아래, 작은 놋쇠 종이 찬 바람에 살짝 흔들려요. 문 옆에 기대 선 작은 빗자루는 밤새 쌓인 눈을 쓸어 둘 준비를 하고 있지요.",
                "쇼윈도 창턱에는 김이 아른거리는 우유병이 놓여 있고, 벽 모퉁이에는 오늘 구울 빵을 만들 밀가루 자루가 가지런히 쌓여 있어요.",
                "빨간 목도리를 두른 눈사람은 소나무 화분 뒤에 빼꼼 숨어 아침 인사를 건네요. 첫눈 맞은 골목 빵집에 숨은 다섯 가지를 찾아 주세요.",
            ],
            "congrats": "골목 빵집의 다섯 가지를 모두 찾았어요! 놋쇠 종이 딸랑 울리며 빵집 문이 열리고, 갓 구운 빵 냄새가 눈 내리는 골목 가득 퍼져 나갑니다. 이제 따뜻한 빵집 안으로 들어가 볼까요?",
            "items": [
                item(
                    "snowman", "빨간 목도리 눈사람", 15.8, 81.6, 8.0,
                    "왼쪽 아래 소나무 화분 뒤, 빨간 목도리를 두르고 빼꼼 고개를 내민 작은 눈사람을 찾아보세요.",
                    "빨간 목도리 눈사람이에요. 소나무 뒤에 숨어서 첫눈을 가장 먼저 맞았대요.",
                    1,
                ),
                item(
                    "broom", "작은 빗자루", 43.7, 67.6, 11.0,
                    "나무 문 왼쪽 벽에 기대어 선, 노란 볏짚이 부챗살처럼 펼쳐진 작은 빗자루를 찾아보세요.",
                    "작은 빗자루예요. 밤새 쌓인 첫눈을 사각사각 쓸어 내면 골목이 반짝반짝해져요.",
                    1,
                ),
                item(
                    "brass_bell", "놋쇠 종", 59.5, 39.5, 4.6,
                    "문 위쪽 쇠 장식 괄호에 매달려, 바람에 살짝 흔들리는 노란 놋쇠 종을 찾아보세요.",
                    "놋쇠 종이에요. 손님이 문을 열 때마다 딸랑, 하고 반갑게 울린답니다.",
                    1,
                ),
                item(
                    "milk_bottle", "따뜻한 우유병", 65.1, 63.3, 4.6,
                    "쇼윈도 왼쪽 창턱, 빨간 천으로 뚜껑을 덮은 하얀 우유병을 찾아보세요.",
                    "따뜻한 우유병이에요. 차가운 눈 내리는 아침, 두 손으로 감싸면 마음까지 따뜻해져요.",
                    1,
                ),
                item(
                    "flour_sacks", "밀가루 자루", 86.2, 85.3, 11.4,
                    "오른쪽 아래 벽 모퉁이에 끈으로 묶어 층층이 쌓아 둔 자루들을 찾아보세요.",
                    "밀가루 자루예요. 하얀 밀가루가 가득 담겨, 오늘 아침 첫 식빵이 될 거예요.",
                    1,
                ),
            ],
            "audio": aud("p1"),
            "congratsAudio": aud("p1_congrats"),
        },
        {
            "id": TID + "_p2",
            "title": "제2쪽 · 김이 모락모락, 오븐과 진열대",
            "image": "themes/%s/p2.jpg" % TID,
            "aspect": [1280, 853],
            "story": [
                "문을 열고 들어가니 고소한 버터 냄새와 함께 빨간 벽돌 오븐의 불빛이 반겨요. 장작이 타닥타닥 타는 소리, 그 위로 하얀 김이 모락모락 피어오릅니다.",
                "왼쪽 나무 선반에는 갓 구운 빵들이 줄지어 앉아 있고, 맨 아래 칸에는 커다란 유리병 옆으로 네모난 식빵이 반듯하게 놓여 있어요.",
                "밀가루가 살짝 뿌려진 작업대에는 놋쇠 접시 두 개가 달린 나무 저울, 보송보송 부풀어 오른 반죽 볼, 그리고 체크무늬 천을 덮은 바구니 속 크루아상이 한가득이에요.",
                "오븐 앞 돌 선반 위 구리 주전자는 벌써 하얀 김을 뿜고 있지요. 빵집 안쪽에 숨은 다섯 가지를 찾아 주세요.",
            ],
            "congrats": "빵집 안의 다섯 가지를 모두 찾았어요! 오븐 문이 활짝 열리고, 갓 구운 크루아상과 식빵 냄새가 집 안 가득 퍼집니다. 오늘 아침, 따뜻한 빵 한 조각과 함께 토요일을 시작해요.",
            "items": [
                item(
                    "wood_scale", "나무 저울", 16.4, 81.8, 13.5,
                    "작업대 왼쪽 끝, 밀가루 항아리 앞에 놓인 놋쇠 접시 두 개 달린 나무 저울을 찾아보세요.",
                    "나무 저울이에요. 밀가루를 한 숟갈씩 달아 정확하게 반죽을 만들지요.",
                    2,
                ),
                item(
                    "bread_loaf", "갓 구운 식빵", 36.4, 55.9, 7.1,
                    "왼쪽 선반 맨 아래 칸, 커다란 유리병 옆에 가지런히 앉은 네모난 빵을 찾아보세요.",
                    "갓 구운 식빵이에요. 겉은 노릇하고 속은 폭신폭신해요.",
                    2,
                ),
                item(
                    "croissant", "갓 구운 크루아상", 42.9, 71.3, 4.5,
                    "작업대 가운데, 체크무늬 천이 덮인 바구니 사이로 빼꼼 고개를 내민 노란 빵을 찾아보세요.",
                    "크루아상이에요. 결결이 부풀어 오른 겹겹의 버터 향이 솔솔 나요.",
                    2,
                ),
                item(
                    "dough_bowl", "부풀어 오른 반죽 볼", 58.7, 77.6, 8.0,
                    "작업대 오른쪽, 밀대 옆에서 하얀 반죽이 볼록하게 부푼 커다란 그릇을 찾아보세요.",
                    "반죽 볼이에요. 두 배로 부풀어 오른 반죽을 보면 오늘 빵이 기대돼요.",
                    2,
                ),
                item(
                    "copper_kettle", "구리 주전자", 66.4, 55.8, 7.5,
                    "오븐 앞 돌 선반 위, 장작 더미 옆에서 하얀 김을 뿜는 붉은 주전자를 찾아보세요.",
                    "구리 주전자예요. 김이 모락모락 나요. 따뜻한 차 한 잔 내리기 딱 좋아요.",
                    2,
                ),
            ],
            "audio": aud("p2"),
            "congratsAudio": aud("p2_congrats"),
        },
    ],
    "audioNote": "BGM: AI 음악도구(music CLI)로 새로 생성한 연주곡(보컬 없음, 60.000초, 모노 44.1kHz 96kbps, -19.5 LUFS, 도입 무음 0, 2초 페이드 아웃). 성우: f SunHiNeural · m InJoonNeural(-4%).",
    "introAudio": aud("intro"),
    "endingAudio": aud("ending"),
}


def check_lengths(t):
    lim = [("title", t["title"], 60), ("subtitle", t["subtitle"], 120), ("ending", t["ending"], 900)]
    for s in t["intro"]:
        lim.append(("intro", s, 200))
    for p in t["pages"]:
        for s in p["story"]:
            lim.append(("story", s, 300))
        lim.append(("title", p["title"], 60))
        lim.append(("congrats", p["congrats"], 300))
        for it in p["items"]:
            lim.append(("hint", it["hint"], 200))
            lim.append(("line", it["line"], 200))
    bad = [(k, len(v), m) for k, v, m in lim if len(v) > m]
    if bad:
        raise SystemExit("길이 초과: %r" % bad)
    # 쪽별 원 겹침 검사 (가로 % 기준 r, 세로는 853/1280 로 환산)
    for pi, p in enumerate(t["pages"], 1):
        its = p["items"]
        for i in range(len(its)):
            for j in range(i + 1, len(its)):
                a, b = its[i], its[j]
                dx = a["x"] - b["x"]
                dy = (a["y"] - b["y"]) * 853 / 1280
                d = (dx * dx + dy * dy) ** 0.5
                print("  쪽%d %-13s–%-13s d=%.2f  r합=%.2f  여유=%+.2f" % (pi, a["key"], b["key"], d, a["r"] + b["r"], d - a["r"] - b["r"]))
                if d < a["r"] + b["r"]:
                    raise SystemExit("쪽%d 원 겹침: %s-%s d=%.1f rsum=%.1f" % (pi, a["key"], b["key"], d, a["r"] + b["r"]))


def main():
    force = "--force" in sys.argv
    check_lengths(THEME)
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    shelves = data.setdefault("shelves", [])
    for i, s in enumerate(shelves):
        if isinstance(s, dict) and s.get("name"):
            shelves[i] = s["name"]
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
    data["updatedAt"] = datetime.datetime.now(
        datetime.timezone(datetime.timedelta(hours=9))).replace(microsecond=0).isoformat()
    out = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    CATALOG.write_text(out, encoding="utf-8")
    print("테마 %d편 저장 · %d bytes (minify) · shelves=%d" % (len(themes), CATALOG.stat().st_size, len(shelves)))


if __name__ == "__main__":
    main()
