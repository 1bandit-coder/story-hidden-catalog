#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""💕 연애 1호 《솔로 하우스: 첫눈에 들킨 속마음》 — 명랑·순정만화 캐구 전면 개편(v3).

  2026-12-20 — 기존 구판(solo_heart_signal)은 폐기하고, 《나는 솔로》 16기식
  '넘겨짚은 소문 · 전달 오류 · 오해 연쇄 → 한밤중 테라스 3자 대면' 심리 갈등 구조만
  가져와 100% 오리지널 캐릭터(도윤·서아·지우·하진)의 2쪽 숨은그림 스토리로 다시 쓴다.

  · id        solo_house
  · 그림      themes/solo_house/p1.jpg · p2.jpg (1280×853, 한국 레트로 명랑·순정만화 + 캐구)
  · BGM       bgm/bgm_solo_house.mp3 (기존 60초 어쿠스틱 연주곡 승계 · -19.5 LUFS)
  · 성우 음원 python3 make_audio.py --theme solo_house --write-catalog --force

    python3 add_solo_house.py
"""
import json
import os
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(ROOT, "catalog.json")
TID = "solo_house"
OLD_ID = "solo_heart_signal"


def item(key, name, x, y, r, hint, line, page, icon=None):
    d = {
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
    }
    if icon:
        d["icon"] = icon
    return d


THEME = {
    "id": TID,
    "bgm": f"bgm/bgm_{TID}.mp3",
    "title": "솔로 하우스: 첫눈에 들킨 속마음",
    "subtitle": "명랑·순정만화로 다시 읽는 한밤중 테라스 오해 풀이 · 소품 연애극 2쪽",
    "accent": "#d15c86",
    "shelf": "💕 연애",
    "preview": True,
    "cover": f"themes/{TID}/p2.jpg",
    "coverFocus": [50, 42],
    "intro": [
        "겨울 햇살이 드는 솔로 하우스 거실. 같은 집에 사는 도윤·서아·지우·하진은 어느새 서로의 눈빛을 살피는 사이가 되었어요. 도윤과 서아는 아무도 모르게 마음을 나누고 있었지요.",
        "그런데 그날 오후, 지우가 손으로 입을 가린 채 의미심장하게 속삭입니다. '어제 밤에 도윤 씨가 테라스에서 누군가에게 꽃다발을 건네는 걸 봤어요. 서아 씨가 아닌 것 같던데…'",
        "그 한마디는 하진의 입을 거쳐 서아의 귀에 닿으며 조금씩 다른 이야기로 바뀌었고, 거실의 공기는 순식간에 차가워졌어요. 도윤은 손사래를 치며 설명하려 했지만 말은 목에 걸리고 맙니다.",
        "그날 밤 11시 반, 약속도 없이 테라스에서 마주 선 두 사람. 거실의 네 가지 소품과 테라스에 남은 네 가지 흔적을 찾아, 넘겨짚은 소문 너머의 진짜 마음을 확인해 주세요.",
    ],
    "ending": "밤 11시 반의 테라스, 도윤이 준비한 건 다른 누군가가 아니라 서아를 위한 작은 기념일이었습니다. 한 달 전 첫눈 날 처음으로 마음을 확인한 두 사람을 위해, 그는 꽃다발을 감추듯 준비하고 테라스를 닦아 두고 유자차 두 잔을 따라 두었던 거지요. 지우가 본 꽃다발도, 하진이 옮기며 어긋난 이야기도 모두 서아를 향한 마음에서 시작된 것이었어요. '남의 말 대신 직접 물어보길 잘했어.' 서아가 웃으며 물으면, 도윤은 빨개진 얼굴로 꽃다발의 산호색 리본을 조심스레 풀어 그녀의 손목에 감아 주었습니다. 랜턴 불빛 아래 두 사람의 그림자가 나란히 겹치고, 테라스 너머 밤하늘에 올해 첫눈이 소복소복 내리기 시작했어요.",
    "pages": [
        {
            "id": f"{TID}_p1",
            "title": "오후의 거실, 엇갈린 시선과 한 마디",
            "image": f"themes/{TID}/p1.jpg",
            "aspect": [1280, 853],
            "hero": {"name": "서아", "cx": 31, "cy": 42},
            "story": [
                "겨울 오후, 솔로 하우스 거실에 따스한 햇살이 쏟아집니다. 소파에 앉은 서아가 핑크 리본 머리핀을 만지작거리며 웃고 있고, 그런 그녀를 바라보던 도윤은 눈이 마주치자 얼른 손사래를 칩니다.",
                "서아 앞 민트색 머그잔에는 김이 모락모락 피어오르는 유자차. 그 컵은 도윤이 매일 아침 서아 자리에 맞춰 씻어 두는 머그잔이었어요. 하지만 두 사람은 아직 그 마음을 입 밖에 꺼내지 못했지요.",
                "그때 소파 뒤에 기대 있던 지우가 손으로 입을 가린 채 나지막이 속삭입니다. '어제 밤에 도윤 씨가 테라스에서 꽃다발을 들고 있던데요? 서아 씨가 아닌 다른 사람이었던 것 같은데…'",
                "티테이블에는 붉은 하트 씰로 봉한 접힌 메모지와 열린 립밤 케이스가 놓여 있고, 사이드 테이블의 탁상 시계는 밤 11시 반을 가리킨 채 째깍째깍. 지우의 한마디는 순식간에 거실을 한 바퀴 돌았습니다.",
                "소파와 티테이블 곳곳에 숨은 네 가지 소품을 찾아, 엇갈리기 시작한 두 사람의 마음을 읽어 보세요.",
            ],
            "congrats": "네 가지 소품을 모두 찾았어요! 탁상 시계가 가리키는 밤 11시 반이 코앞으로 다가오고 있어요.",
            "items": [
                item("desk_clock", "탁상 시계", 6.6, 73.5, 4.2,
                     "왼쪽 아래 작은 사이드 테이블 위, 밤 11시 반을 가리키는 작은 원형 탁상 시계를 찾아보세요.",
                     "도윤이 테라스 약속을 위해 슬쩍 맞춰 둔 탁상 시계예요. 째깍째깍, 거실의 시간은 오늘 밤 11시 반을 향해 가고 있었습니다.",
                     1, "🕰️"),
                item("mint_mug", "민트색 머그잔", 40.2, 78.6, 4.4,
                     "티테이블 왼쪽, 김이 모락모락 피어오르는 민트색 머그잔을 찾아보세요.",
                     "서아가 아껴 쓰는 민트색 머그잔이에요. 매일 아침 이 컵에 따뜻한 유자차를 채워 두는 사람은 다름 아닌 도윤이었답니다.",
                     1, "☕"),
                item("folded_note", "접힌 메모지", 53.4, 78.6, 5.2,
                     "티테이블 한가운데, 붉은 하트 씰로 봉한 접힌 메모지를 찾아보세요.",
                     "도윤이 서아에게 몰래 전하려던 메모지예요. '오늘 밤 11시 반, 테라스에서 꼭.' 지우가 먼저 발견해 호기심에 들춰본 것이 오해의 씨앗이 되었지요.",
                     1, "💌"),
                item("lip_balm", "열린 립밤 케이스", 65.4, 78.8, 4.3,
                     "티테이블 오른쪽, 뚜껑이 활짝 열린 분홍빛 립밤 케이스를 찾아보세요.",
                     "지우의 립밤이에요. 립밤 뚜껑에 비친 서아의 얼굴을 슬쩍 살피며 입을 가린 지우가, 그때 의미심장한 한마디를 속삭였답니다.",
                     1, "💄"),
            ],
            "audio": {"f": f"themes/{TID}/audio/f/p1.mp3", "m": f"themes/{TID}/audio/m/p1.mp3"},
            "congratsAudio": {"f": f"themes/{TID}/audio/f/p1_congrats.mp3",
                              "m": f"themes/{TID}/audio/m/p1_congrats.mp3"},
        },
        {
            "id": f"{TID}_p2",
            "title": "한밤중 테라스, 소문 너머의 진실",
            "image": f"themes/{TID}/p2.jpg",
            "aspect": [1280, 853],
            "hero": {"name": "서아", "cx": 31, "cy": 42},
            "story": [
                "밤 11시 반, 별이 총총한 겨울 하늘 아래 솔로 하우스 테라스가 랜턴 불빛으로 노랗게 물듭니다. 서아는 팔짱을 낀 채 눈을 붉히고 서 있고, 도윤은 가슴에 한 손을 얹은 채 조심스레 그녀를 부릅니다.",
                "테라스 기둥 위에는 도윤이 한 시간 전부터 켜 두고 기다린 랜턴이 놓여 있었어요. 넘어지지 말라고, 오는 길이 어둡지 말라고 발밑을 밝혀 둔 불빛이었지요.",
                "테이블 위에는 김이 다 식어 버린 찻잔, 그 옆에는 크림빛 장미 꽃다발과 산호색 리본이 놓여 있습니다. 난간에는 눈비에 젖은 의자를 닦아 둔 손수건까지 걸려 있네요.",
                "서아는 불쑥 물었습니다. '어제 그 꽃다발, 누구 주려고 했어?' 도윤이 천천히 웃으며 답했어요. '한 달 전 첫눈 날, 우리가 처음 약속한 날이잖아. 남의 말 대신 직접 물어봐 줘서 고마워.'",
                "네 가지 흔적을 모두 찾아, 소문 너머에 숨어 있던 도윤의 진심을 확인해 보세요.",
            ],
            "congrats": "네 가지 흔적을 모두 찾았어요! 오해는 밤하늘 별처럼 사르르 녹고, 테라스에 두 사람의 웃음이 번집니다.",
            "items": [
                item("terrace_lantern", "테라스 랜턴", 13.6, 68.5, 5.5,
                     "왼쪽 아래 나무 기둥 위, 주황빛으로 환하게 빛나는 테라스 랜턴을 찾아보세요.",
                     "도윤이 한 시간 전부터 켜 두고 기다린 랜턴이에요. 서아가 넘어지지 않도록, 그리고 오는 길이 외롭지 않도록 발밑을 밝혀 두었지요.",
                     2, "🏮"),
                item("cold_teacup", "식어버린 찻잔", 46.4, 70.2, 4.0,
                     "테라스 테이블 위, 김이 다 식어 버린 찻잔을 찾아보세요.",
                     "11시에 도윤이 따라 둔 유자차 두 잔이에요. 서아가 나와 주길 바라며 한참을 혼자 기다리는 동안, 차는 이렇게 식어 버렸답니다.",
                     2, "🍵"),
                item("bouquet_ribbon", "꽃다발 리본", 56.5, 70.0, 6.5,
                     "테이블 위 찻잔 옆, 크림빛 장미 꽃다발에 묶인 산호색 리본을 찾아보세요.",
                     "한 달 전 첫눈 날 처음으로 마음을 나눈 기념일을 위해 도윤이 준비한 꽃다발이에요. 지우가 테라스에서 본 건 바로 이 꽃다발—향한 곳은 처음부터 서아 한 사람이었어요.",
                     2, "💐"),
                item("wet_handkerchief", "젖은 손수건", 86.7, 81.5, 5.0,
                     "오른쪽 아래 난간에 걸린, 분홍 하트 자수가 놓인 젖은 흰 손수건을 찾아보세요.",
                     "도윤이 눈비에 젖은 테라스 의자와 난간을 닦아 둔 손수건이에요. 서아의 치맛자락이 젖지 않게, 그런 것까지 미리 챙겨 둔 사람이었습니다.",
                     2, "🤍"),
            ],
            "audio": {"f": f"themes/{TID}/audio/f/p2.mp3", "m": f"themes/{TID}/audio/m/p2.mp3"},
            "congratsAudio": {"f": f"themes/{TID}/audio/f/p2_congrats.mp3",
                              "m": f"themes/{TID}/audio/m/p2_congrats.mp3"},
        },
    ],
    "introAudio": {"f": f"themes/{TID}/audio/f/intro.mp3", "m": f"themes/{TID}/audio/m/intro.mp3"},
    "endingAudio": {"f": f"themes/{TID}/audio/f/ending.mp3", "m": f"themes/{TID}/audio/m/ending.mp3"},
}


def main():
    with open(CATALOG, encoding="utf-8") as f:
        data = json.load(f)
    themes = data["themes"]
    # 구판(solo_heart_signal)이 있던 자리에 그대로 끼워 책장 순서를 지킨다.
    idx = next((i for i, t in enumerate(themes) if t.get("id") in (OLD_ID, TID)), None)
    themes = [t for t in themes if t.get("id") not in (OLD_ID, TID)]
    if idx is None or idx > len(themes):
        idx = len(themes)
    themes.insert(idx, THEME)
    data["themes"] = themes
    kst = timezone(timedelta(hours=9))
    data["updatedAt"] = datetime.now(kst).replace(microsecond=0).isoformat()
    with open(CATALOG, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("갱신:", TID, "— 테마", len(themes), "편 · updatedAt", data["updatedAt"])


if __name__ == "__main__":
    main()
