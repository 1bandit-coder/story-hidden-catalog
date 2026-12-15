#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《심야 미술관의 사라진 왕관》 코난풍 작화·BGM 업그레이드 검증.

실제 catalog.json(로컬 서버로 서빙)을 앱 v1.0.12 HTML 엔진에 그대로 밀어 넣고
책장 → 1·2·3쪽 단서(9개, 새 좌표 그대로 클릭) → 범인 지목 → 사건 해설 → 완독까지 눌러 본다.

    python3 verify_museum_conan.py
"""
import json
import os
import pathlib
import socket
import subprocess
import sys
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

_LIBS = "/workspace/.tools/courtlibs/root/usr/lib/x86_64-linux-gnu"
if os.path.isdir(_LIBS):
    os.environ["LD_LIBRARY_PATH"] = _LIBS + ":" + os.environ.get("LD_LIBRARY_PATH", "")

from PIL import Image, ImageDraw, ImageFont  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

CAT = pathlib.Path("/workspace/work/story-hidden-catalog")
ROOT = pathlib.Path("/workspace/work/StoryHiddenObject_v112")
ASSETS = ROOT / "app" / "src" / "main" / "assets"
OUT = pathlib.Path("/workspace/downloads")
SHOTS = pathlib.Path("/workspace/tmp_coord/shots")
CHROME = "/workspace/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell"
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

BRIDGE = """
window.__tts = [];
window.AndroidTTS = { speak: function (t) { window.__tts.push(t); }, stop: function () {},
  isReady: function () { return true; }, isSpeaking: function () { return false; } };
window.AndroidAdmin = { isEnabled: function () { return true; }, isOn: function () { return false; },
  setOn: function () { return false; }, toggle: function () { return false; }, version: function () { return '1.0.12'; } };
window.AndroidTvServer = { isTv: function () { return false; }, name: function () { return '거실 TV'; },
  address: function () { return ''; }, connected: function () { return false; },
  setBooks: function () {}, state: function () {} };
window.AndroidTvRemote = { isTv: function () { return false; }, savedUrl: function () { return ''; },
  open: function () {}, forgetSaved: function () {} };
"""

notes, problems = [], []


def check(ok, label):
    (notes if ok else problems).append(("OK   " if ok else "FAIL ") + label)
    print(("OK   " if ok else "FAIL ") + label)
    return ok


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def serve(directory):
    handler = lambda *a, **kw: SimpleHTTPRequestHandler(*a, directory=str(directory), **kw)
    port = free_port()
    httpd = ThreadingHTTPServer(("127.0.0.1", port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port


def absolutize(cat, base):
    def fix(v):
        return base + "/" + v if isinstance(v, str) and v and not v.startswith(("data:", "http")) else v

    for t in cat["themes"]:
        for k in ("cover", "bgm"):
            t[k] = fix(t.get(k))
        for k in ("introAudio", "endingAudio"):
            if isinstance(t.get(k), dict):
                t[k] = {kk: fix(vv) for kk, vv in t[k].items()}
        for p in t["pages"]:
            p["image"] = fix(p["image"])
            for k in ("audio", "congratsAudio"):
                if isinstance(p.get(k), dict):
                    p[k] = {kk: fix(vv) for kk, vv in p[k].items()}
            for it in p["items"]:
                for k in ("audio", "hintAudio"):
                    if isinstance(it.get(k), dict):
                        it[k] = {kk: fix(vv) for kk, vv in it[k].items()}
    return cat


def trim_dark(im, margin=10):
    """가장자리의 단색(어두운) 여백을 잘라 낸다 — 세로로 긴 앱 화면이 칸에 꽉 차게."""
    g = im.convert("RGB")
    w, h = g.size
    bg = g.getpixel((2, 2))
    px = g.load()

    def row_has(r):
        for x in range(0, w, 3):
            c = px[x, r]
            if abs(c[0] - bg[0]) + abs(c[1] - bg[1]) + abs(c[2] - bg[2]) > 24:
                return True
        return False

    def col_has(cidx):
        for y in range(0, h, 3):
            c = px[cidx, y]
            if abs(c[0] - bg[0]) + abs(c[1] - bg[1]) + abs(c[2] - bg[2]) > 24:
                return True
        return False

    top = next((r for r in range(h) if row_has(r)), 0)
    bot = next((r for r in range(h - 1, -1, -1) if row_has(r)), h - 1)
    left = next((c for c in range(w) if col_has(c)), 0)
    right = next((c for c in range(w - 1, -1, -1) if col_has(c)), w - 1)
    box = (max(0, left - margin), max(0, top - margin), min(w, right + 1 + margin), min(h, bot + 1 + margin))
    return g.crop(box)


def compose(shots, labels, out_path, cols=2, cell=(820, 560), trim=False, crop_px=None):
    """각 그림을 같은 칸(기본 820x560)에 비율 유지로 맞춰 붙인다."""
    cw, ch = cell
    pad, gap, head = 22, 18, 44
    rows = (len(labels) + cols - 1) // cols
    canvas = Image.new("RGB", (cw * cols + pad * 2 + gap * (cols - 1),
                                (ch + head) * rows + pad * 2 + gap * (rows - 1)), (10, 14, 26))
    d = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype(FONT, 27)
    except Exception:
        font = ImageFont.load_default()
    for k, (src, label) in enumerate(zip(shots, labels)):
        im = Image.open(src).convert("RGB")
        if crop_px is not None:
            cut = crop_px[k] if isinstance(crop_px, (list, tuple)) else crop_px
            if cut:
                im = im.crop((0, 0, im.width, min(im.height, cut)))
        if trim:
            im = trim_dark(im)
        sc = min(cw / im.width, ch / im.height)
        im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
        r, c = divmod(k, cols)
        x = pad + c * (cw + gap)
        y = pad + r * (ch + head + gap)
        d.text((x + 2, y + 4), label, fill=(255, 226, 158), font=font)
        canvas.paste(im, (x + (cw - im.width) // 2, y + head + (ch - im.height) // 2))
    canvas.save(out_path)
    print("preview:", out_path, canvas.size)
    return out_path


def item_point(pg, key):
    return pg.evaluate("""(key) => {
      const p = curPage(), it = p.items.find(i => i.key === key);
      const r = document.querySelector('#stage').getBoundingClientRect();
      return { x: r.left + it.x / 100 * r.width, y: r.top + it.y / 100 * r.height };
    }""", key)


def start_page(pg):
    pg.wait_for_selector("#card button", timeout=10000)
    pg.click("#card button")
    pg.wait_for_function("() => !document.getElementById('card').classList.contains('on')", timeout=6000)
    pg.wait_for_timeout(200)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    SHOTS.mkdir(parents=True, exist_ok=True)

    cat = json.loads((CAT / "catalog.json").read_text(encoding="utf-8"))
    museum = [t for t in cat["themes"] if t["id"] == "museum_crown"][0]

    # ---------- ① 파일·카탈로그 ----------
    check(museum["bgm"] == "bgm/bgm_conan_mystery.mp3", "BGM 경로 = bgm/bgm_conan_mystery.mp3")
    check((CAT / museum["bgm"]).is_file(), "BGM 파일 존재 (%.0f KB)" % ((CAT / museum["bgm"]).stat().st_size / 1024))
    check(all(p["image"].endswith(".jpg") for p in museum["pages"]), "그림 3쪽 모두 .jpg")
    check(museum["cover"].endswith("cover.jpg"), "표지 = cover.jpg")
    check(museum.get("mode") == "csi" and museum.get("category") == "🔍 CSI 추리", "mode/category 유지 (csi · 🔍 CSI 추리)")
    case = museum["case"]
    check([s["name"] for s in case["suspects"]] == ["한지우", "윤세라", "박도현"], "용의자 3명 그대로")
    check(case["culprit"] == "dohyun" and len(case["proof"]) == 4 and len(case["steps"]) == 5, "범인·증거 4·해설 5단계 그대로")
    n_items = sum(len(p["items"]) for p in museum["pages"])
    check(n_items == 9, "단서 9개 (쪽당 3개)")
    nf = len(list((CAT / "themes/museum_crown/audio/f").glob("*.mp3")))
    nm = len(list((CAT / "themes/museum_crown/audio/m").glob("*.mp3")))
    check(nf == 26 and nm == 26, "성우 음원 여 %d · 남 %d (총 %d)" % (nf, nm, nf + nm))

    httpd, port = serve(CAT)
    base = "http://127.0.0.1:%d" % port
    test_cat = absolutize(json.loads(json.dumps(cat)), base)

    errors = []
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=CHROME,
            args=["--no-sandbox", "--allow-file-access-from-files",
                  "--autoplay-policy=no-user-gesture-required"])
        ctx = browser.new_context(viewport={"width": 412, "height": 1500}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True, locale="ko-KR", color_scheme="dark")
        ctx.add_init_script(BRIDGE)
        pg = ctx.new_page()
        audio_env = []

        def on_console(m):
            if m.type != "error":
                return
            # 헤드리스 크롬에는 오디오 장치가 없어 WebAudio 가 내는 환경 경고 — 페이지 오류가 아니다.
            if "AudioContext encountered an error" in m.text:
                audio_env.append(m.text)
                return
            errors.append("console: " + m.text)

        pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
        pg.on("console", on_console)
        pg.goto("file://" + str(ASSETS / "index.html"))
        pg.wait_for_timeout(500)
        pg.evaluate("() => { Voice.mode = 'off'; Sfx.on = false; }")
        pg.evaluate("(j) => window.storyThemesCatalog(JSON.stringify(j))", test_cat)
        pg.wait_for_timeout(700)

        # ---------- ② 책장 ----------
        shelf = pg.evaluate("""() => ({
          books: BOOKS.map(b => ({ id: b.id, title: b.title, mode: b.mode || '', cat: b.category || '' })),
          groups: Array.from(document.querySelectorAll('.grpHead b')).map(e => e.textContent),
          tabs: Array.from(document.querySelectorAll('#shelfTabs button, .tab')).map(e => e.textContent.trim()),
          badges: Array.from(document.querySelectorAll('.modeBadge')).map(e => e.textContent),
        })""")
        idx = [b["id"] for b in shelf["books"]].index("museum_crown")
        check(idx >= 0, "책장에 《심야 미술관의 사라진 왕관》이 꽂힌다 (%d번째)" % (idx + 1))
        check(shelf["books"][idx]["mode"] == "csi", "카탈로그의 mode=csi 가 화면까지 온다")
        check("CSI" in shelf["books"][idx]["cat"] or any("CSI" in g for g in shelf["groups"]),
              "🔍 CSI 추리 책장/탭이 있다 %s" % shelf["groups"])
        pg.screenshot(path=str(SHOTS / "01-shelf.png"))

        # ---------- ③ 표지·소개 ----------
        pg.evaluate("(i) => openSpread(i)", idx)
        pg.wait_for_timeout(900)
        spr = pg.evaluate("""() => ({ t: document.getElementById('sprTitle').textContent,
          cover: getComputedStyle(document.querySelector('#spread .sprCover')).backgroundImage.slice(0, 90),
          start: document.getElementById('sprStart').textContent })""")
        check("사라진 왕관" in spr["t"], "책 소개가 열린다 (%s)" % spr["t"])
        check("cover.jpg" in spr["cover"], "표지(코난풍 포스터)가 소개에 뜬다")
        pg.screenshot(path=str(SHOTS / "02-spread.png"))
        try:
            pg.locator("#sprCover").screenshot(path=str(SHOTS / "02-cover.png"))
        except Exception as e:
            print("cover shot skipped:", e)
        pg.click("#sprStart")
        pg.wait_for_timeout(1000)
        check(pg.evaluate("() => document.querySelector('#card button').textContent") == "단서 찾기 시작",
              "도입 카드 버튼 = '단서 찾기 시작'")

        # BGM
        bgm_now = pg.evaluate("() => (typeof Bgm !== 'undefined' ? Bgm.url : '') || ''")
        check("bgm_conan_mystery.mp3" in str(bgm_now), "책을 열면 새 코난풍 BGM 이 걸린다 (%s)" % str(bgm_now)[-40:])

        start_page(pg)
        pg.wait_for_timeout(600)

        # ---------- ④ 1쪽 ----------
        img_state = pg.evaluate("""() => { const im = document.getElementById('sceneImg');
          return { w: im.naturalWidth, h: im.naturalHeight, cls: im.className,
                   rect: (() => { const r = document.querySelector('#stage').getBoundingClientRect();
                                  return [Math.round(r.width), Math.round(r.height)]; })() }; }""")
        check(img_state["w"] == 1280 and img_state["h"] == 853,
              "1쪽 그림이 실제로 로딩된다 (%dx%d)" % (img_state["w"], img_state["h"]))
        pg.screenshot(path=str(SHOTS / "03-p1.png"))

        found = []
        for key in ("case_lock", "shoe_print", "gem"):
            pt = item_point(pg, key)
            pg.mouse.click(pt["x"], pt["y"])
            pg.wait_for_timeout(600)
            res = pg.evaluate("""(key) => { const p = curPage(); const it = p.items.find(i => i.key === key);
              const b = document.querySelector('.heroBubble');
              return { found: foundOf(loadProg(BOOKS[G.bi]), curPage()).includes(key), bubble: b ? b.textContent : '' }; }""", key)
            found.append(res["found"])
            if key == "case_lock":
                check(res["found"] and "열쇠" in res["bubble"], "자물쇠 좌표가 맞는다 — 단서 말풍선: %s" % res["bubble"][:38])
                pg.screenshot(path=str(SHOTS / "04-p1-clue.png"))
        check(all(found), "1쪽 단서 3개 모두 새 좌표에서 잡힌다 %s" % found)
        pg.locator("#stage").screenshot(path=str(SHOTS / "03-p1-done.png"))

        pg.wait_for_function("() => cur === 'game' && G.pi === 1", timeout=20000)
        check(True, "1쪽을 마치면 2쪽으로 넘어간다")
        start_page(pg)
        pg.wait_for_timeout(500)

        # ---------- ⑤ 2쪽 ----------
        p2 = pg.evaluate("""() => ({ w: document.getElementById('sceneImg').naturalWidth,
          title: document.getElementById('hudTitle') ? document.getElementById('hudTitle').textContent : '' })""")
        check(p2["w"] == 1280, "2쪽 그림 로딩")
        pg.screenshot(path=str(SHOTS / "05-p2.png"))
        found = []
        for key in ("work_log", "slippers", "door_log"):
            pt = item_point(pg, key)
            pg.mouse.click(pt["x"], pt["y"])
            pg.wait_for_timeout(600)
            res = pg.evaluate("""(key) => { const p = curPage(); const it = p.items.find(i => i.key === key);
              const b = document.querySelector('.heroBubble');
              return { found: foundOf(loadProg(BOOKS[G.bi]), curPage()).includes(key), bubble: b ? b.textContent : '' }; }""", key)
            found.append(res["found"])
            if key == "work_log":
                check(res["found"] and "22시" in res["bubble"], "복원 일지 좌표가 맞는다 — %s" % res["bubble"][:38])
        check(all(found), "2쪽 단서 3개 모두 새 좌표에서 잡힌다 %s" % found)
        pg.locator("#stage").screenshot(path=str(SHOTS / "05-p2-done.png"))

        pg.wait_for_function("() => cur === 'game' && G.pi === 2", timeout=20000)
        check(True, "2쪽을 마치면 3쪽으로 넘어간다")
        start_page(pg)
        pg.wait_for_timeout(500)

        # ---------- ⑥ 3쪽 ----------
        p3 = pg.evaluate("() => document.getElementById('sceneImg').naturalWidth")
        check(p3 == 1280, "3쪽 그림 로딩")
        pg.screenshot(path=str(SHOTS / "06-p3.png"))
        found = []
        for key in ("cctv", "call_log", "entry_log"):
            pt = item_point(pg, key)
            pg.mouse.click(pt["x"], pt["y"])
            pg.wait_for_timeout(600)
            res = pg.evaluate("""(key) => { const p = curPage(); const it = p.items.find(i => i.key === key);
              const b = document.querySelector('.heroBubble');
              return { found: foundOf(loadProg(BOOKS[G.bi]), curPage()).includes(key), bubble: b ? b.textContent : '' }; }""", key)
            found.append(res["found"])
            if key == "entry_log":
                check(res["found"] and "22시 7분" in res["bubble"], "출입 기록 좌표가 맞는다 — %s" % res["bubble"][:40])
                pg.screenshot(path=str(SHOTS / "07-p3-clue.png"))
        check(all(found), "3쪽 단서 3개 모두 새 좌표에서 잡힌다 %s" % found)
        pg.locator("#stage").screenshot(path=str(SHOTS / "06-p3-done.png"))

        # ---------- ⑦ 범인 지목 → 해설 → 완독 ----------
        pg.wait_for_function("() => cur === 'case'", timeout=30000)
        case_ui = pg.evaluate("""() => ({ sus: Array.from(document.querySelectorAll('#caseBody .susCard')).map(e => e.dataset.sid),
          clues: document.querySelectorAll('#caseBody .nbChip').length })""")
        check(len(case_ui["sus"]) == 3 and case_ui["clues"] == 9,
              "지목 화면: 용의자 3명 · 모은 단서 9개 (%d/%d)" % (len(case_ui["sus"]), case_ui["clues"]))
        pg.wait_for_timeout(1400)
        pg.screenshot(path=str(SHOTS / "08-suspect.png"))
        pg.evaluate("() => { const b = document.getElementById('caseBody'); b.scrollTop = 520; }")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(SHOTS / "08b-suspect.png"))

        pg.click('#caseBody .susCard[data-sid="jiwoo"]')
        pg.wait_for_timeout(700)
        wrong = pg.evaluate("""() => { const c = document.querySelector('#caseBody .susCard[data-sid="jiwoo"]');
          const h = c.querySelector('.susHint');
          return { cur, wrong: c.classList.contains('wrong'), hint: h && !h.hidden ? h.textContent : '' }; }""")
        check(wrong["wrong"] and len(wrong["hint"]) > 10, "틀린 지목은 빨간 테두리 + 단서 힌트")

        pg.click('#caseBody .susCard[data-sid="dohyun"]')
        pg.wait_for_timeout(1200)
        sol = pg.evaluate("""() => ({ ttl: document.getElementById('caseStep').textContent,
          body: document.getElementById('caseBody').textContent,
          steps: document.querySelectorAll('.solSteps li').length,
          proof: (document.querySelector('.solProof') || {}).textContent || '' })""")
        check("해설" in sol["ttl"] and sol["steps"] == 5, "정답 → 사건 해설 5단계 (진행: %s)" % sol["ttl"])
        check("박도현" in sol["body"], "범인 박도현을 짚는다")
        check("「" in sol["proof"], "결정적 증거를 찾은 단서 이름으로 인용")
        pg.screenshot(path=str(SHOTS / "09-solution.png"))

        # 완독 화면까지 — 해설 화면의 '사건 종결 ▶'
        pg.get_by_text("사건 종결", exact=False).first.click()
        pg.wait_for_timeout(1500)
        end = pg.evaluate("""() => ({ cur,
          txt: (document.getElementById('finish') || {}).textContent || '' })""")
        check(end["cur"] == "finish", "사건 종결 → 완독 화면까지 간다 (cur=%s)" % end["cur"])
        check("왕관" in end["txt"] or "완독" in end["txt"], "완독 화면 문장이 나온다")
        pg.screenshot(path=str(SHOTS / "10-end.png"))

        # ---------- ⑧ 밤/낮 ----------
        pg.evaluate("() => window.storyNight && window.storyNight(true)")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(SHOTS / "11-night.png"))

        check(len(errors) == 0, "자바스크립트 오류 0 %s" % (errors[:3] if errors else ""))
        print("참고: 헤드리스 오디오 장치 없음 경고 %d건(환경)" % len(audio_env))
        browser.close()
    httpd.shutdown()

    print("\n=== 결과: 통과 %d · 실패 %d ===" % (len(notes), len(problems)))
    if problems:
        for p_ in problems:
            print(" ", p_)
        return 1

    compose([SHOTS / "03-p1-done.png", SHOTS / "05-p2-done.png", SHOTS / "06-p3-done.png", SHOTS / "02-cover.png"],
            ["① 1쪽 · 제1전시실 — 열린 자물쇠 · 구두 자국 · 사파이어",
             "② 2쪽 · 복원실 — 복원 일지 · 덧신 · 출입 단말기",
             "③ 3쪽 · 경비실 — 경비원 CCTV · 출입 기록 · 통화 기록",
             "④ 코난풍 표지 (책 소개 카드)"],
            OUT / "심야미술관-코난풍-완성-미리보기.png", cols=2)
    compose([SHOTS / "08-suspect.png", SHOTS / "09-solution.png"],
            ["⑤ 범인은 누구? (용의자 3명 · 단서 9개)", "⑥ 사건 해설 (5단계)"],
            OUT / "심야미술관-코난풍-추리-미리보기.png", cols=2, cell=(470, 1198), crop_px=(2100, 1760))
    return 0


if __name__ == "__main__":
    sys.exit(main())
