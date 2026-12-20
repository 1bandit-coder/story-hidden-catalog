#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_catalog.py 검사 — v2.0.1 의 `dragOrder`·쪽 타이머, v2.0.2 의 `endingVideo`·`dragTarget.impact`,
v2.0.7 의 무소품 배경(`cleanBg`).

    cd /workspace/work/story-hidden-catalog && python3 test_validate_catalog.py

① 실제 catalog.json(19편)이 그대로 통과한다.
② 새 선택 항목이 빠진 옛 카탈로그도 그대로 통과한다(하위 호환 — 15편 영향 없음).
③ 값이 틀리면 그 자리를 짚어 준다(1 이상의 정수 · 1~3600초 · 30자).
④ 같은 쪽에 같은 dragOrder 가 둘이면 잡는다.
"""
import json
import pathlib
import tempfile

import validate_catalog

ROOT = pathlib.Path(__file__).resolve().parent
OK, BAD = [], []


def expect(name, cond, detail=""):
    (OK if cond else BAD).append(name + ("" if cond else " — " + detail))
    print(("OK   " if cond else "FAIL ") + name + ("" if cond else " — " + detail))


def run(data) -> int:
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
        path = pathlib.Path(f.name)
    try:
        return validate_catalog.check(path)
    finally:
        path.unlink()


def problems_of(data):
    """check() 의 출력을 모아 본다(문제 개수 대신 문구로 확인)."""
    import io
    import contextlib

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = run(data)
    return code, buf.getvalue()


def base_catalog() -> dict:
    """실제 카탈로그를 그대로 쓰되, 그림·음원 파일 확인은 통과하도록 1편만 남긴다."""
    data = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    return data


def main() -> int:
    real = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))

    # ① 정상 19편
    expect("실제 catalog.json 19편이 통과한다", run(real) == 0)

    # ② 옛 카탈로그(새 항목 없음)도 그대로 통과한다 — chili_shrimp 만 새 항목을 뺀다.
    old = json.loads(json.dumps(real))
    for t in old["themes"]:
        for p in t["pages"]:
            p.pop("timerSeconds", None)
            p.pop("timerLabel", None)
            p.pop("cleanBg", None)
            for it in p["items"]:
                it.pop("dragOrder", None)
    expect("dragOrder·타이머·cleanBg 가 없는 옛 카탈로그도 통과한다", run(old) == 0)

    # ③ 값이 틀린 경우 — 그 자리를 짚는다
    def broken(mutate):
        d = json.loads(json.dumps(real))
        t = next(x for x in d["themes"] if x["id"] == "chili_shrimp")
        mutate(t["pages"][1])
        return problems_of(d)

    code, out = broken(lambda p: p["items"][2].__setitem__("dragOrder", 0))
    expect("dragOrder 0 은 1 이상 정수가 아니라고 짚는다", code == 1 and "dragOrder" in out, out[-200:])

    code, out = broken(lambda p: p["items"][2].__setitem__("dragOrder", "1"))
    expect("dragOrder 문자열은 거부한다", code == 1 and "dragOrder" in out, out[-200:])

    code, out = broken(lambda p: p["items"][2].__setitem__("dragOrder", 2))
    expect("같은 쪽 dragOrder 중복을 잡는다", code == 1 and "dragOrder 2" in out, out[-200:])

    code, out = broken(lambda p: p.__setitem__("timerSeconds", 0))
    expect("timerSeconds 0 은 1~3600초가 아니라고 짚는다", code == 1 and "timerSeconds" in out, out[-200:])

    code, out = broken(lambda p: p.__setitem__("timerSeconds", 4000))
    expect("timerSeconds 4000 은 너무 길다고 짚는다", code == 1 and "timerSeconds" in out, out[-200:])

    code, out = broken(lambda p: p.__setitem__("timerSeconds", 30.5))
    expect("timerSeconds 소수는 정수가 아니라고 짚는다", code == 1 and "timerSeconds" in out, out[-200:])

    code, out = broken(lambda p: p.__setitem__("timerLabel", ""))
    expect("빈 timerLabel 을 거부한다", code == 1 and "timerLabel" in out, out[-200:])

    code, out = broken(lambda p: p.__setitem__("timerLabel", "가" * 31))
    expect("31자 timerLabel 은 30자까지라고 짚는다", code == 1 and "timerLabel" in out, out[-200:])

    code, out = broken(lambda p: p.pop("timerSeconds"))
    expect("timerLabel 만 있으면 timerSeconds 를 요구한다", code == 1 and "timerSeconds" in out, out[-200:])

    # ⑤ v2.0.2 — 엔딩 영상(endingVideo) · 포격 연출(dragTarget.impact)
    def with_video(**patch):
        d = json.loads(json.dumps(real))
        t = next(x for x in d["themes"] if x["id"] == "hansando_battle")
        t.update(patch)
        return d

    code, out = problems_of(with_video(endingVideo="themes/hansando_battle/no-such.mp4"))
    expect("없는 엔딩 영상 파일을 짚는다", code == 1 and "endingVideo" in out, out[-200:])

    code, out = problems_of(with_video(endingVideo="themes/hansando_battle/ending.txt"))
    expect("mp4 가 아닌 엔딩 영상을 거부한다", code == 1 and "endingVideo" in out, out[-200:])

    code, out = problems_of(with_video(endingVideo="../ending.mp4"))
    expect("테마 밖으로 나가는 엔딩 영상 경로를 거부한다", code == 1 and "endingVideo" in out, out[-200:])

    code, out = problems_of(with_video(endingVideo="https://example.test/ending.mp4"))
    expect("https 엔딩 영상 주소는 받는다", code == 0, out[-200:])

    def with_impact(value):
        d = json.loads(json.dumps(real))
        t = next(x for x in d["themes"] if x["id"] == "hansando_battle")
        t["pages"][1]["items"][2]["dragTarget"]["impact"] = value
        return d

    code, out = problems_of(with_impact("laser"))
    expect("모르는 impact 이름을 짚는다", code == 1 and "impact" in out, out[-200:])

    code, out = problems_of(with_impact(""))
    expect("빈 impact 를 짚는다", code == 1 and "impact" in out, out[-200:])

    code, out = problems_of(with_impact("cannon"))
    expect("impact cannon 은 통과한다", code == 0, out[-200:])

    # ⑤-b v2.0.5 — 착지 연출 구분자(dragTarget.fx): battle / move
    def with_fx(value):
        d = json.loads(json.dumps(real))
        t = next(x for x in d["themes"] if x["id"] == "hansando_battle")
        t["pages"][1]["items"][2]["dragTarget"]["fx"] = value
        return d

    code, out = problems_of(with_fx("laser"))
    expect("모르는 fx 이름을 짚는다", code == 1 and "fx" in out, out[-200:])

    code, out = problems_of(with_fx(""))
    expect("빈 fx 를 짚는다", code == 1 and "fx" in out, out[-200:])

    code, out = problems_of(with_fx("battle"))
    expect("fx battle 은 통과한다", code == 0, out[-200:])

    code, out = problems_of(with_fx("move"))
    expect("fx move 는 통과한다", code == 0, out[-200:])

    # v2.0.5 실제 값 — 한산도 대첩 2쪽 거북선 battle · 판옥선 move
    h2 = next(x for x in real["themes"] if x["id"] == "hansando_battle")
    hfx = {i["key"]: (i.get("dragTarget") or {}).get("fx") for i in h2["pages"][1]["items"]}
    expect("2쪽 거북선은 fx battle · 판옥선은 fx move",
           hfx.get("geobukseon") == "battle" and hfx.get("right_wing_panokseon") == "move", repr(hfx))

    # ④ 고친 뒤의 실제 값 — 2쪽 30초 · 고추기름 1 · 쪽파와 통깨 2
    t = next(x for x in real["themes"] if x["id"] == "chili_shrimp")
    p2 = t["pages"][1]
    expect("《원팬 칠리새우》2쪽은 30초 타이머", p2.get("timerSeconds") == 30 and p2.get("timerLabel") == "소스 30초 볶기",
           repr((p2.get("timerSeconds"), p2.get("timerLabel"))))
    orders = {it["key"]: it.get("dragOrder") for it in p2["items"] if it.get("dragOrder")}
    expect("2쪽 드래그 차례 — 고추기름 1 · 쪽파와 통깨 2", orders == {"chili_oil": 1, "garnish_plate": 2}, repr(orders))
    expect("《원팬 칠리새우》는 아직 preview(관리자만) 이다", t.get("preview") is True)

    # v2.0.2 실제 값 — 한산도 대첩 2쪽 포격 + 엔딩 영상
    h = next(x for x in real["themes"] if x["id"] == "hansando_battle")
    expect("《한산도 대첩》에 엔딩 영상이 걸려 있다",
           h.get("endingVideo") == "themes/hansando_battle/ending.mp4", repr(h.get("endingVideo")))
    drags = {i["key"]: (i.get("dragTarget") or {}).get("impact") for i in h["pages"][1]["items"]}
    expect("2쪽 거북선·오른쪽 날개 판옥선이 impact cannon",
           drags.get("geobukseon") == "cannon" and drags.get("right_wing_panokseon") == "cannon", repr(drags))
    others = [x["id"] for x in real["themes"] if x["id"] != "hansando_battle" and x.get("endingVideo")]
    expect("엔딩 영상은 한산도 대첩과 뮤직비디오 1편 두 곳에 있다", sorted(others) == ["mv_rainy_stage"], repr(others))
    size = (ROOT / h["endingVideo"]).stat().st_size
    expect("엔딩 영상이 1.5~2.5MB 안팎이다 (%.2fMB)" % (size / 1048576), 1_000_000 <= size <= 2_700_000, str(size))

    # v2.0.2 엔딩 영상 — 뮤직비디오 1편(가편)
    mv = next(x for x in real["themes"] if x["id"] == "mv_rainy_stage")
    expect("《비 오는 밤의 앙코르》는 가편(preview) 이다", mv.get("preview") is True)
    expect("《비 오는 밤의 앙코르》는 뮤직비디오 책장에 있다",
           mv.get("shelf") == "🎬 뮤직비디오" and "뮤직비디오" in real.get("shelves", []),
           repr((mv.get("shelf"), real.get("shelves"))))
    msize = (ROOT / mv["endingVideo"]).stat().st_size
    expect("뮤직비디오 엔딩 영상이 3MB 이하다 (%.2fMB)" % (msize / 1048576), msize <= 3 * 1024 * 1024, str(msize))
    drags_mv = [(i["key"], (i.get("dragTarget") or {}).get("label")) for i in mv["pages"][1]["items"] if i.get("dragTarget")]
    expect("뮤직비디오 2쪽에 드래그 미션 2개(마이크·악보)",
           [d[0] for d in drags_mv] == ["encore_mic", "glowing_score"], repr(drags_mv))

    # ⑥ v2.0.7 — 무소품 배경(cleanBg): 형식·테마 안 경로·파일 존재
    def with_clean_bg(value):
        d = json.loads(json.dumps(real))
        t = next(x for x in d["themes"] if x["id"] == "chili_shrimp")
        t["pages"][0]["cleanBg"] = value
        return d

    code, out = problems_of(with_clean_bg("themes/chili_shrimp/p1_none.jpg"))
    expect("없는 cleanBg 파일을 짚는다", code == 1 and "cleanBg" in out, out[-200:])

    code, out = problems_of(with_clean_bg("themes/chili_shrimp/p1_bg.txt"))
    expect("그림이 아닌 cleanBg 를 거부한다", code == 1 and "cleanBg" in out, out[-200:])

    code, out = problems_of(with_clean_bg("../p1_bg.jpg"))
    expect("테마 밖으로 나가는 cleanBg 경로를 거부한다", code == 1 and "cleanBg" in out, out[-200:])

    code, out = problems_of(with_clean_bg("themes/chili_shrimp/p1_bg.jpg"))
    expect("제자리 cleanBg 는 통과한다", code == 0, out[-200:])

    # 실제 값 — 드래그 미션이 있는 7쪽 모두 cleanBg 가 있고, 파일 크기가 같은 쪽 image 와 같다(1280×853).
    drag_pages = [(t["id"], i + 1, p) for t in real["themes"] for i, p in enumerate(t["pages"])
                  if any(it.get("dragTarget") for it in p["items"])]
    expect("드래그 미션 7쪽이 모두 cleanBg 를 갖는다",
           len(drag_pages) == 7 and all(p.get("cleanBg") == "themes/%s/p%d_bg.jpg" % (tid, n) for tid, n, p in drag_pages),
           repr([(tid, n, p.get("cleanBg")) for tid, n, p in drag_pages]))
    mism = []
    for tid, n, p in drag_pages:
        bg = ROOT / p["cleanBg"]
        if not bg.is_file():
            mism.append((tid, n, "missing"))
            continue
        b = bg.stat().st_size
        if not (150_000 <= b <= 600_000):
            mism.append((tid, n, b))
    expect("cleanBg 7장이 150~600KB 안판이다", not mism, repr(mism))

    # 크기는 같은 쪽 image 와 1픽셀도 달라서는 안 된다(앱이 덮어쓸 때 어긋난다).
    try:
        from PIL import Image
        dims = []
        for tid, n, p in drag_pages:
            a = Image.open(ROOT / p["image"]).size
            b = Image.open(ROOT / p["cleanBg"]).size
            if a != b:
                dims.append((tid, n, a, b))
        expect("cleanBg 가 같은 쪽 그림과 같은 픽셀 크기다", not dims, repr(dims))
    except ImportError:
        print("SKIP cleanBg 크기 대조 — PIL 없음")

    # ⑦ v2.0.14 — 💕 연애 추리 모드(mode: match · 말풍선 복선 · matchChars · matchLinks · matchCouples · matchAudio)
    # 2026-12-20 — 《비밀의 애장품》은 solo_keepsake(2쪽 숨은그림)로 대체되어 match 모드 테마가 없다. 그때는 이 묶음을 건너뛴다.
    km = next((x for x in real["themes"] if x["id"] == "secret_keepsake_match"), None)
    if km is None:
        print("SKIP 💕 연애 추리(mode: match) 검사 — 카탈로그에 match 테마가 없습니다(2026-12-20 solo_keepsake로 대체)")
    else:
        expect("《비밀의 애장품》은 mode match · 소품 화살표 4쌍 · 주인 8명 · 2쪽 화살표 4개 · 진짜 커플 1쌍",
               km.get("mode") == "match" and len(km.get("matchPairs") or []) == 4
               and len(km.get("matchChars") or []) == 8 and len(km.get("matchLinks") or []) == 4
               and len(km.get("matchCouples") or []) == 1,
               repr((km.get("mode"), len(km.get("matchPairs") or []), len(km.get("matchChars") or []),
                     len(km.get("matchLinks") or []), len(km.get("matchCouples") or []))))
        expect("《비밀의 애장품》 엔딩은 진짜 커플(미래·재민) 이야기",
               "미래와 재민" in km.get("ending", "") and "여덟 사람" not in km.get("ending", ""))
        expect("v2.0.14 — 플로팅 복선(whisper) 배지를 없앴다",
               all(not it.get("whisper") for pg in km["pages"] for it in pg["items"]))
        clue_to = {"pocket_watch": "다은", "pearl_pin": "준호", "film_camera": "하니", "knit_gloves": "재민",
                   "two_postcards": "미래", "ring_case": "소연", "sparkler": "도현", "invite_envelope": "시우"}
        km_items = {it["key"]: it for pg in km["pages"] for it in pg["items"]}
        expect("8개 소품 모두 말풍선 line 안에 복선(마음이 향한 상대)을 녹였다",
               all(clue_to[k] in (km_items[k].get("line") or "") for k in clue_to),
               repr({k: clue_to[k] in (km_items[k].get("line") or "") for k in clue_to}))
        expect("《비밀의 애장품》 소개·쪽 이야기에서 플로팅 단서 문구를 걷어냈다",
               "플로팅" not in " ".join(km.get("intro") or [])
               and "플로팅" not in " ".join(sum([pg.get("story") or [] for pg in km["pages"]], []))
               and "플로팅" not in (km.get("subtitle") or ""))
        expect("진짜 커플은 미래·재민",
               sorted(km["matchCouples"][0]["ids"]) == ["jaemin", "mirae"], repr(km["matchCouples"][0]["ids"]))
        gm = {c["id"]: c.get("gender") for c in km["matchChars"]}
        expect("v2.0.14 — 주인 8명 모두 여(f)/남(m) 4명씩 나뉜다",
               set(gm.values()) == {"f", "m"}
               and {k for k, v in gm.items() if v == "f"} == {"soyeon", "mirae", "hani", "daeun"}
               and {k for k, v in gm.items() if v == "m"} == {"dohyun", "siwoo", "jaemin", "junho"}, repr(gm))
        expect("3·4단계 공통 대사 5개에 성우 mp3 가 붙어 있다",
               len(km.get("matchAudio") or {}) == 5
               and set(km["matchAudio"].keys()) == {"p3Intro", "p3Wrong", "p3Done", "p4Intro", "p4Wrong"}
               and all((v.get("audio") or {}).get("f") and (v.get("audio") or {}).get("m")
                       for v in km["matchAudio"].values()))
        expect("3단계 소품 화살표·4단계 화살표·커플 대사에 성우 mp3 가 붙어 있다",
               all(p.get("audio", {}).get("f") for p in km["matchPairs"])
               and all(l.get("audio", {}).get("f") for l in km["matchLinks"])
               and bool(km["matchCouples"][0].get("audio", {}).get("f")))
        expect("8명 모두 종이 인형 sprite 파일이 있다",
               all((ROOT / c["sprite"]).is_file() for c in km["matchChars"]))

        def broken_match(mutate):
            d = json.loads(json.dumps(real))
            t = next(x for x in d["themes"] if x["id"] == "secret_keepsake_match")
            mutate(t)
            return problems_of(d)

        code, out = broken_match(lambda t: t["matchPairs"][0].__setitem__("right", "no_such_item"))
        expect("matchPairs 의 없는 소품 key 를 짚는다", code == 1 and "matchPairs" in out, out[-200:])

        code, out = broken_match(lambda t: t["matchPairs"][1].__setitem__("left", t["matchPairs"][0]["left"]))
        expect("matchPairs 의 중복 left 소품을 짚는다", code == 1 and "matchPairs" in out, out[-200:])

        code, out = broken_match(lambda t: t["matchChars"][0].__setitem__("name", ""))
        expect("matchChars 의 빈 이름을 짚는다", code == 1 and "matchChars" in out, out[-200:])

        code, out = broken_match(lambda t: t["matchChars"][0].__setitem__("item", "no_item"))
        expect("matchChars 의 없는 소품을 짚는다", code == 1 and "matchChars" in out, out[-200:])

        code, out = broken_match(lambda t: t["matchChars"][1].__setitem__("item", t["matchChars"][0]["item"]))
        expect("matchChars 의 중복 소품을 짚는다", code == 1 and "matchChars" in out, out[-200:])

        code, out = broken_match(lambda t: t["matchChars"][0].__setitem__("sprite", "themes/secret_keepsake_match/chars/none.png"))
        expect("matchChars 의 없는 sprite 파일을 짚는다", code == 1 and "sprite" in out, out[-200:])

        code, out = broken_match(lambda t: t["matchLinks"][0].__setitem__("from", "nobody"))
        expect("matchLinks 의 모르는 from 을 짚는다", code == 1 and "matchLinks" in out, out[-200:])

        code, out = broken_match(lambda t: t["matchLinks"][1].__setitem__("item", t["matchLinks"][0]["item"]))
        expect("matchLinks 의 중복 item 을 짚는다", code == 1 and "matchLinks" in out, out[-200:])

        def swap_links(t):
            a, b = t["matchLinks"][0], t["matchLinks"][2]
            a["item"], b["item"] = b["item"], a["item"]
        code, out = broken_match(swap_links)
        expect("화살표가 바뀌어 서로를 향하지 않게 되면 matchCouples 와 다르다고 짚는다", code == 1 and "matchCouples" in out, out[-200:])

        code, out = broken_match(lambda t: t["matchCouples"][0].__setitem__("ids", ["dohyun", "daeun"]))
        expect("matchCouples 가 화살표상 서로를 향한 짝이 아니면 짚는다", code == 1 and "matchCouples" in out, out[-200:])

        code, out = broken_match(lambda t: t.pop("matchChars"))
        expect("mode match 인데 matchChars 가 없으면 짚는다", code == 1 and "matchChars" in out, out[-200:])

        code, out = broken_match(lambda t: t.pop("matchLinks"))
        expect("mode match 인데 matchLinks 가 없으면 짚는다", code == 1 and "matchLinks" in out, out[-200:])

        code, out = broken_match(lambda t: t.pop("matchCouples"))
        expect("mode match 인데 matchCouples 가 없으면 짚는다", code == 1 and "matchCouples" in out, out[-200:])

        code, out = broken_match(lambda t: t["matchAudio"]["p3Intro"].__setitem__("line", ""))
        expect("matchAudio 의 빈 대사를 짚는다", code == 1 and "matchAudio" in out, out[-200:])

        code, out = broken_match(lambda t: t["matchAudio"].__setitem__("p9Nope", {"line": "x"}))
        expect("matchAudio 의 모르는 키를 짚는다", code == 1 and "matchAudio" in out, out[-200:])

        code, out = broken_match(lambda t: t["pages"][0]["items"][0].__setitem__("whisper", "가" * 121))
        expect("whisper 가 120자를 넘으면 짚는다", code == 1 and "whisper" in out, out[-200:])

        code, out = broken_match(lambda t: t["matchChars"][0].__setitem__("gender", "x"))
        expect("matchChars 의 잘못된 gender 를 짚는다", code == 1 and "gender" in out, out[-200:])

        def not_match(d):
            t = next(x for x in d["themes"] if x["id"] == "secret_keepsake_match")
            t.pop("mode", None)

        d2 = json.loads(json.dumps(real))
        not_match(d2)
        code, out = problems_of(d2)
        expect("match 데이터가 있는데 mode 가 match 가 아니면 짚는다", code == 1 and "mode" in out, out[-200:])

        # 옛 v2.0.12 형식(matchPeople 만 있는 책)도 통과한다 — 하위 호환
        oldm = json.loads(json.dumps(real))
        t_old = next(x for x in oldm["themes"] if x["id"] == "secret_keepsake_match")
        for k in ("matchChars", "matchLinks", "matchCouples", "matchAudio"):
            t_old.pop(k, None)
        t_old["matchPeople"] = [
            {"id": "pearl_ring", "left": {"name": "머리핀의 주인"}, "right": {"name": "반지의 주인"}, "line": "두 사람"}
        ]
        t_old["matchPairs"] = [{"id": "pearl_ring", "left": "pearl_pin", "right": "ring_case", "line": "머리핀과 반지"}]
        code, out = problems_of(oldm)
        expect("옛 v2.0.12 matchPeople 형식도 그대로 통과한다", code == 0, out[-300:])

    # ⑧ v2.0.19 재발 방지 — 모든 편의 소품 대사·힌트·쪽·소개의 성우 음원(f·m)이 실제 mp3 로 있어야 한다.
    def broken_audio(mutate):
        d = json.loads(json.dumps(real))
        t = next(x for x in d["themes"] if x["id"] == "scarborough_fair")
        mutate(t)
        return problems_of(d)

    code, out = broken_audio(lambda t: t["pages"][1]["items"][1].pop("hintAudio"))
    expect("소품 hintAudio 가 없으면 짚는다(무음·TTS 방지)",
           code == 1 and "힌트" in out and "성우 음원이 없습니다" in out, out[-300:])

    code, out = broken_audio(lambda t: t["pages"][1]["items"][1].pop("audio"))
    expect("소품 audio 가 없으면 짚는다(선택지 대사)", code == 1 and "성우 음원이 없습니다" in out, out[-300:])

    code, out = broken_audio(lambda t: t["pages"][0]["items"][0]["hintAudio"].pop("m"))
    expect("힌트 음원에서 남성(m) 성우가 빠지면 짚는다",
           code == 1 and "m 성우 음원이 빠졌습니다" in out, out[-300:])

    code, out = broken_audio(lambda t: t["pages"][0]["items"][0]["audio"].pop("f"))
    expect("소품 대사에서 여성(f) 성우가 빠지면 짚는다",
           code == 1 and "f 성우 음원이 빠졌습니다" in out, out[-300:])

    code, out = broken_audio(lambda t: t["pages"][0]["items"][0]["hintAudio"].__setitem__("f", "themes/scarborough_fair/audio/f/no_such_hint.mp3"))
    expect("없는 성우 mp3 파일은 참고가 아니라 고칠 곳으로 짚는다",
           code == 1 and "음원 파일이 없습니다" in out, out[-300:])

    code, out = broken_audio(lambda t: t["pages"][0]["items"][0]["hintAudio"].__setitem__("f", t["pages"][0]["items"][0]["hintAudio"]["m"]))
    expect("여성·남성 음원이 같은 파일이면 짚는다",
           code == 1 and "같은 파일" in out, out[-300:])

    code, out = broken_audio(lambda t: t["pages"][0].pop("audio"))
    expect("쪽 내레이션 audio 가 없으면 짚는다", code == 1 and "성우 음원이 없습니다" in out, out[-300:])

    code, out = broken_audio(lambda t: t["pages"][0].pop("congratsAudio"))
    expect("쪽 축하 인사 congratsAudio 가 없으면 짚는다", code == 1 and "성우 음원이 없습니다" in out, out[-300:])

    code, out = broken_audio(lambda t: t.pop("introAudio"))
    expect("책 소개 introAudio 가 없으면 짚는다", code == 1 and "성우 음원이 없습니다" in out, out[-300:])

    code, out = broken_audio(lambda t: t.pop("endingAudio"))
    expect("엔딩 endingAudio 가 없으면 짚는다", code == 1 and "성우 음원이 없습니다" in out, out[-300:])

    def broken_csi(mutate):
        d = json.loads(json.dumps(real))
        t = next(x for x in d["themes"] if x["id"] == "museum_crown")
        mutate(t)
        return problems_of(d)

    code, out = broken_csi(lambda t: t["case"]["suspects"][0].pop("wrongAudio"))
    expect("CSI 오답 대사가 있는데 wrongAudio 가 없으면 짚는다",
           code == 1 and "용의자" in out and "성우 음원이 없습니다" in out, out[-300:])

    # 실제 mp3 바이트 검사 — 작은 파일·MP3 헤더가 아닌 파일
    tmp_audio = ROOT / "themes" / "scarborough_fair" / "audio" / "f" / "_tmp_guard_test.mp3"
    try:
        tmp_audio.write_bytes(b"not an mp3 file " * 100)
        code, out = broken_audio(lambda t: t["pages"][0]["items"][0]["hintAudio"].__setitem__("f", "themes/scarborough_fair/audio/f/_tmp_guard_test.mp3"))
        expect("MP3 헤더가 아닌 파일을 짚는다", code == 1 and "MP3 파일이 아닙니다" in out, out[-300:])

        tmp_audio.write_bytes(b"ID3" + b"\x00" * 10)
        code, out = broken_audio(lambda t: t["pages"][0]["items"][0]["hintAudio"].__setitem__("f", "themes/scarborough_fair/audio/f/_tmp_guard_test.mp3"))
        expect("1KB 미만의 빈 mp3 를 짚는다", code == 1 and "너무 작습니다" in out, out[-300:])
    finally:
        try:
            tmp_audio.unlink()
        except OSError:
            pass

    # 실제 34편 전수 — 모든 소품에 audio·hintAudio(f·m)가 있고, 파일이 1KB 이상 유효한 mp3 다.
    missing_fields = []
    bad_files = []
    total_items = 0
    for t in real["themes"]:
        for p in t["pages"]:
            for it in p["items"]:
                total_items += 1
                for k in ("audio", "hintAudio"):
                    v = it.get(k)
                    if not isinstance(v, dict) or not v.get("f") or not v.get("m"):
                        missing_fields.append((t["id"], it.get("key"), k))
                    else:
                        for voice in ("f", "m"):
                            fp = ROOT / v[voice]
                            if not fp.is_file():
                                bad_files.append((t["id"], it.get("key"), k, voice, "missing"))
                            else:
                                head = fp.open("rb").read(4)
                                if fp.stat().st_size < 1000 or not validate_catalog.is_mp3_bytes(head):
                                    bad_files.append((t["id"], it.get("key"), k, voice, fp.stat().st_size))
    expect("34편 모든 소품에 성우 음원 audio·hintAudio(f·m) 필드가 있다", not missing_fields, repr(missing_fields[:5]))
    expect("34편 모든 소품 성우 음원 파일이 실제 유효한 mp3(≥1KB)다", not bad_files, repr(bad_files[:5]))
    expect("검사한 소품 수가 300개 이상이다", total_items >= 300, str(total_items))

    print("\n통과 %d · 실패 %d" % (len(OK), len(BAD)))
    return 0 if not BAD else 1


if __name__ == "__main__":
    raise SystemExit(main())
