#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""💕 연애 2호 《비밀의 애장품: 그림자 뒤의 짝》 — 명랑·순정만화 캐구 완성(v3).

  2026-12-20 — 기존 구 연애 2호(secret_keepsake_match, 8인 match 모드)는 폐기하고,
  《나는 솔로》 9기식 '자존심 때문에 쿨한 척 엇갈리는 마음 vs 끝까지 흔들리지 않는
  진심 직진' 심리 갈등 구조만 가져와 100% 오리지널 캐릭터(태오·유나·민서·준호)의
  2쪽 숨은그림 스토리로 다시 쓴다.

  · id        solo_keepsake
  · 그림      themes/solo_keepsake/p1.jpg · p2.jpg (1280×853, 한국 레트로 명랑·순정만화 + 캐구)
  · BGM       bgm/bgm_solo_keepsake.mp3 (기존 60초 로맨틱 왈츠 연주곡 승계 · -19.5 LUFS)
  · 성우 음원 python3 make_audio.py --theme solo_keepsake --write-catalog --force

    python3 add_solo_keepsake.py
"""
import json
import os
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(ROOT, "catalog.json")
TID = "solo_keepsake"
OLD_ID = "secret_keepsake_match"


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
    "title": "비밀의 애장품: 그림자 뒤의 짝",
    "subtitle": "쿨한 척 숨긴 마음과 한결같은 진심 직진 · 연애 숨은그림 2쪽",
    "accent": "#a8587a",
    "shelf": "💕 연애",
    "preview": True,
    "cover": f"themes/{TID}/p2.jpg",
    "coverFocus": [50, 42],
    "intro": [
        "연말이 다가온 솔로 하우스. 어느 저녁, 네 사람은 각자 아끼는 물건 하나를 식탁 위에 꺼내 놓고 그 안에 담긴 마음을 이야기하는 '애장품의 밤'을 열었어요.",
        "사실 모두의 시선은 한 사람에게 쏠려 있었습니다. 유나는 자존심 때문에 쿨한 척 딴청을 피우며 준호 쪽을 흘깃거렸고, 민서는 그런 태오의 진심을 말없이 지켜보았지요.",
        "태오는 흔들림 없이 유나만 바라보았지만, 유나는 좀처럼 솔직해지지 않았어요. '먼저 좋아한다고 말하면 지는 것 같아서.' 그녀의 입에서는 그런 말만 흘러나왔지요.",
        "식탁 위 네 가지 애장품과 비 오는 날의 정원에 남은 네 가지 흔적을 찾아, 자존심 뒤에 숨은 진짜 마음과 마지막 선택을 확인해 주세요.",
    ],
    "ending": "비 오는 정원의 마지막 선택은, 태오의 노란 투명 우산 아래로 유나가 조심스레 한 걸음 들어선 것이었습니다. '먼저 말하면 지는 거라고 생각했는데…' 유나가 볼을 붉힌 채 중얼거리자, 태오는 우산 손잡이를 그녀의 손에 쥐여 주며 말했어요. '그럼 지금부터는 내가 이기게 해 주세요.' 울타리의 하트 자물쇠, 돌 난간 위 유리병 편지, 빗물에 젖어 더 붉어진 장미까지—모든 흔적은 처음부터 그녀 한 사람을 향한 진심이었지요. 벤치에 앉아 있던 민서는 조용히 미소를 지으며 접어 둔 우산을 챙겨 자리를 비켜 주었습니다. 빗방울이 잦아든 정원에, 두 사람의 그림자가 한 우산 아래 나란히 겹쳤어요.",
    "pages": [
        {
            "id": f"{TID}_p1",
            "title": "밤의 테이블, 쿨한 척 숨긴 애장품",
            "image": f"themes/{TID}/p1.jpg",
            "aspect": [1280, 853],
            "hero": {"name": "유나", "cx": 22, "cy": 37},
            "story": [
                "밤이 깊은 솔로 하우스 다이닝 룸. 따뜻한 펜던트 조명 아래 네 사람이 둘러앉아 각자의 애장품을 나무 식탁 위에 꺼내 놓았어요.",
                "유나는 팔짱을 낀 채 턱을 살짝 들고, 애써 쿨한 표정으로 준호 쪽을 흘깃거립니다. 하지만 그녀의 볼은 어느새 발그레 붉어져 있네요.",
                "태오는 한 손을 가슴에 얹은 채 유나만 바라보며 진심을 전하려 하고, 준호는 팔짱을 낀 채 시큰둥한 얼굴로 고개를 돌리고 있어요.",
                "뒤편 주방 카운터 곁에 선 민서는 따뜻한 컵을 쥔 채, 그런 태오의 진심을 조용히 지켜보고 있습니다. 말 대신 눈빛만으로 오가는 삼각 기류가 식탁 위에 잔잔히 번지지요.",
                "식탁 위에 놓인 네 가지 애장품을 찾아, 각 물건에 숨겨진 마음의 주인을 읽어 보세요.",
            ],
            "congrats": "네 가지 애장품을 모두 찾았어요! 식탁의 불빛이 사그라들자, 창밖에서 빗방울이 두드리기 시작합니다.",
            "items": [
                item("fountain_pen", "만년필", 28.2, 80.5, 7.4,
                     "식탁 왼쪽 냅킨 위, 금빛 펜촉이 반짝이는 짙은 와인색 만년필을 찾아보세요.",
                     "태오의 만년필이에요. 고백하고 싶은 말을 종이에 적었다가 여러 번 지우기를 반복한 끝에, 결국 직접 말하겠다며 챙겨 온 펜이랍니다.",
                     1, "🖋️"),
                item("rabbit_keychain", "토끼 열쇠고리", 41.8, 82.8, 8.5,
                     "식탁 한가운데, 긴 귀를 쫑긋 세운 하얀 토끼 인형 열쇠고리와 황동 열쇠를 찾아보세요.",
                     "유나의 가방에 달려 있던 토끼 열쇠고리예요. 쿨한 척하는 그녀가 사실은 좋아하는 사람에게 먼저 다가가지 못할 만큼 겁이 많다는 걸, 태오만은 알고 있답니다.",
                     1, "🐰"),
                item("folded_receipt", "접힌 사진관 영수증", 56.9, 79.3, 7.8,
                     "식탁 가운데 오른쪽, 붉은 원형 도장이 찍힌 채 접혀 있는 크림색 종이 영수증을 찾아보세요.",
                     "민서가 아끼는 오래된 사진관 영수증이에요. 지난겨울 장난삼아 태오에게 찍어 달라고 했던 첫 사진을 찾으러 혼자 다녀온 날의 것이지요.",
                     1, "🧾"),
                item("checkered_scarf", "체크무늬 스카프", 75.3, 84.3, 12.0,
                     "식탁 오른쪽 끝, 단정히 개켜 놓인 붉은 체크무늬 스카프를 찾아보세요.",
                     "준호가 어디서나 들고 다니는 체크무늬 스카프예요. 시큰둥한 얼굴과 달리, 유나가 손 시려워하는 날이면 슬쩍 그녀 자리로 옮겨 두곤 했답니다.",
                     1, "🧣"),
            ],
            "audio": {"f": f"themes/{TID}/audio/f/p1.mp3", "m": f"themes/{TID}/audio/m/p1.mp3"},
            "congratsAudio": {"f": f"themes/{TID}/audio/f/p1_congrats.mp3",
                              "m": f"themes/{TID}/audio/m/p1_congrats.mp3"},
        },
        {
            "id": f"{TID}_p2",
            "title": "비 오는 정원, 마지막 선택의 우산",
            "image": f"themes/{TID}/p2.jpg",
            "aspect": [1280, 853],
            "hero": {"name": "유나", "cx": 42, "cy": 41},
            "story": [
                "그날 저녁 기다리던 비가 내리기 시작했어요. '애장품의 밤'이 끝나고, 쿨한 척 먼저 돌아서려던 유나의 발걸음이 정원 한가운데서 멈췄습니다.",
                "태오가 우산도 없이 비를 맞는 그녀 앞에 다가서, 노란 투명 우산을 활짝 씌워 주었어요. 우산 위로 빗방울이 후두둑 떨어지는 소리만 정원에 퍼지네요.",
                "'먼저 좋아한다고 말하면 지는 것 같아서요.' 유나의 말에 태오가 웃었어요. '지는 것쯤이야, 내가 지면 되잖아요. 나는 처음부터 끝까지 유나 씨 한 사람만 보려고 왔으니까요.'",
                "한 손을 가슴에 얹은 태오의 진심에 유나는 놀란 듯 눈을 크게 뜨고 볼을 붉혔습니다. 뒤편 벤치에 앉아 있던 민서는 두 사람을 바라보며 조용히 미소 지었어요.",
                "빗속 정원 곳곳에 남은 네 가지 흔적을 찾아, 유나가 마지막으로 선택한 우산 아래의 진심을 확인해 보세요.",
            ],
            "congrats": "네 가지 흔적을 모두 찾았어요! 빗방울이 반짝이는 정원에, 두 사람의 웃음이 번집니다.",
            "items": [
                item("yellow_umbrella", "노란 투명 우산", 47.0, 19.5, 15.0,
                     "두 사람의 머리 위, 노란 테두리에 빗방울이 맺힌 투명 우산을 찾아보세요.",
                     "태오가 유나를 위해 챙겨 온 노란 투명 우산이에요. 비를 막기 위해서가 아니라, 우산을 씌워 주는 핑계로 꼭 하고 싶은 말이 있어서였답니다.",
                     2, "☂️"),
                item("padlock_key", "자물쇠 열쇠", 16.9, 59.3, 6.3,
                     "왼쪽 나무 울타리 기둥, 하트 모양 황동 자물쇠에 매달린 작은 열쇠를 찾아보세요.",
                     "정원 울타리에 걸린 하트 자물쇠와 열쇠예요. 지난봄 민서가 두 사람의 마음이 편해지기를 바라며 조용히 채워 둔 것인데, 열쇠를 태오가 건네받아 여태 간직하고 있었지요.",
                     2, "🔐"),
                item("glass_bottle_letter", "유리병 편지", 19.0, 84.2, 8.7,
                     "아래쪽 돌 난간 위, 붉은 리본으로 묶은 편지지를 넣은 마개 달린 유리병을 찾아보세요.",
                     "태오가 유나에게 몰래 써 두었지만 끝내 건네지 못한 편지예요. 빗속에서야 용기를 낸 태오는 이제 이 병을 직접 열어 보여 주려 합니다.",
                     2, "🍾"),
                item("wet_rose", "비에 젖은 장미", 83.8, 87.2, 7.5,
                     "오른쪽 아래 젖은 돌바닥 위, 빗물에 흠뻑 젖어 반짝이는 붉은 장미를 찾아보세요.",
                     "태오가 우산을 씌워 줄 때 슬쩍 떨어뜨린 장미 한 송이예요. '꽃은 비를 맞아도 더 붉어진다'는 말을 유나에게 꼭 해 주고 싶었다고 합니다.",
                     2, "🌹"),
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
    # 구 연애 2호(secret_keepsake_match)가 있던 자리에 그대로 끼워 책장 순서를 지킨다.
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
