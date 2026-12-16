#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《신의 한 수: 이세돌 vs 알파고 제4국》 제2쪽(p2.jpg)을 실제 기보로 다시 그린다.

- 2016-03-13 제4국 공식 기보(알파고 흑 · 이세돌 백) 1~77수를 그대로 놓는다.
  (leesedol_game4.py — Brouwer 기보 모음 + gokifu.com 두 곳 대조)
- 바둑판 위 78수 자리(흑 두 점 사이 끼움)는 비워 두고, 그 정확한 교차점 좌표를
  themes/leesedol_alphago/p2_layout.json 에 적는다. catalog.json 의 dragTarget 은 이 값을 쓴다.
- 19×19 선·화점·돌 배치는 도형으로 직접 계산해 그리므로 좌표 오차가 없다.

    python3 render_leesedol_p2.py            # p2.jpg + p2_layout.json 생성
"""
import json
import math
import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import leesedol_game4 as G4

HERE = pathlib.Path(__file__).resolve().parent
OUT_DIR = HERE / "themes" / "leesedol_alphago"

SS = 2                      # 2배로 그려서 줄인다(안티에일리어싱)
W, H = 1280, 853            # 최종 크기
CW, CH = W * SS, H * SS

# ── 바둑판 기하 (최종 px 기준) ────────────────────────────────────────────────
CELL = 38.0                 # 한 칸
MARGIN = 24.0               # 바깥 선 ~ 판 가장자리
BOARD_SIZE = 18 * CELL + 2 * MARGIN          # 732
BOARD_X, BOARD_Y = 250.0, 60.0               # 판 좌상단
GX0, GY0 = BOARD_X + MARGIN, BOARD_Y + MARGIN  # 좌상단 교차점(a19) = (274, 84)
STONE_R = CELL * 0.482      # 돌 반지름 (~18.3)

# ── 소품 자리 (최종 px 기준 중심) ────────────────────────────────────────────
CLOCK_C = (1126.0, 150.0)
SHEET_C = (120.0, 652.0)
BOWL_C = (1126.0, 712.0)
LONE_STONE_C = (1030.0, 452.0)


def sc(v):
    """최종 px → 그리는 px"""
    return v * SS


def smooth_noise(h, w, cells, seed):
    """부드러운 값 노이즈(작은 난수를 bicubic 으로 키운다)."""
    small = np.random.RandomState(seed).rand(max(2, cells), max(2, cells)).astype(np.float32)
    img = Image.fromarray((small * 255).astype(np.uint8), "L").resize((w, h), Image.BICUBIC)
    return np.asarray(img, np.float32) / 255.0


def wood_texture(h, w, base, seed, vertical=True, contrast=0.16, line_freq=0.085):
    """나뭇결 — 곧게 흐르는 결 + 잔결 + 섬유. base 는 (r,g,b) 0~1."""
    Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
    n_lo = smooth_noise(h, w, 4, seed)
    n_mid = smooth_noise(h, w, 26, seed + 1)
    n_hi = smooth_noise(h, w, 340, seed + 2)
    n_fib = smooth_noise(h, w, 900, seed + 3)
    coord = Y if vertical else X
    across = X if vertical else Y
    # 결을 좌우로 살짝 흔드는 정도는 작게 — 마디(지문)처럼 보이지 않게
    warp = (n_lo - 0.5) * 12.0 + (n_mid - 0.5) * 3.0
    g = 0.5 + 0.5 * np.sin(coord * line_freq + warp * 0.55 + np.sin(across * 0.0031) * 1.1)
    g = g ** 1.6
    long_streak = 0.5 + 0.5 * np.sin(coord * line_freq * 0.17 + warp * 0.30 + n_hi * 1.2)
    tex = 0.50 * g + 0.22 * long_streak + 0.18 * n_fib + 0.10
    tex = 1.0 + (tex - 0.5) * 2.0 * contrast
    tex *= 0.95 + 0.10 * n_mid
    rgb = np.stack([np.clip(c * tex, 0, 1.4) for c in base], axis=-1)
    return np.clip(rgb, 0, 1)


def radial(h, w, cx, cy, rx, ry, power=2.0):
    Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2)
    return np.clip(d, 0, 4) ** power


def make_desk():
    """책상 나무 바탕 + 조명·비네트."""
    base = (0.335, 0.215, 0.135)
    rgb = wood_texture(CH, CW, base, seed=11, vertical=False, contrast=0.20, line_freq=0.07)
    Y, X = np.mgrid[0:CH, 0:CW].astype(np.float32)
    # 왼쪽 위에서 들어오는 따뜻한 빛
    light = 1.30 - 0.52 * radial(CH, CW, CW * 0.06, CH * 0.02, CW * 0.95, CH * 1.05, 1.15)
    light = np.clip(light, 0.42, 1.32)
    warm = np.array([1.06, 1.0, 0.90], np.float32)
    cool = np.array([0.88, 0.92, 1.0], np.float32)
    t = np.clip(1.0 - light, 0, 1)[..., None]
    tint = warm * (1 - t) + cool * t
    rgb = rgb * light[..., None] * tint
    # 아주 옅은 반사(윤기)
    sheen = np.clip(1.0 - radial(CH, CW, CW * 0.20, CH * 0.10, CW * 0.55, CH * 0.45, 2.2), 0, 1) ** 1.4
    rgb = rgb + sheen[..., None] * np.array([0.10, 0.075, 0.045], np.float32)
    return Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")


def rounded_mask(size, radius):
    m = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=radius, fill=255)
    return m


def make_board():
    """나무 바둑판 판때기(그림자 + 나뭇결 + 살짝 들뜬 가장자리)."""
    size = int(round(sc(BOARD_SIZE)))
    rad = int(round(sc(6)))
    tex = wood_texture(size, size, (0.845, 0.700, 0.455), seed=7, vertical=True,
                       contrast=0.13, line_freq=0.055)
    Y, X = np.mgrid[0:size, 0:size].astype(np.float32)
    # 판 위 조명: 왼쪽 위 밝고 오른쪽 아래 어둡게
    u, v = X / size, Y / size
    shade = 1.16 - 0.36 * (0.55 * u + 0.45 * v)
    gloss = np.clip(1.0 - ((u - 0.30) ** 2 * 3.1 + (v - 0.20) ** 2 * 3.4), 0, 1) ** 2
    rgb = tex * shade[..., None] + gloss[..., None] * np.array([0.055, 0.044, 0.026], np.float32)
    # 가장자리를 따라 도는 어두운 테 (판의 두께감)
    edge = np.clip((1.0 - np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) * 44.0), 0, 1)
    rgb *= (1.0 - 0.30 * edge)[..., None]
    board = Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")
    mask = rounded_mask(size, rad)
    board.putalpha(mask)
    # 판 밝은 모서리 하이라이트
    hi = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(hi)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=rad, outline=(255, 240, 205, 70), width=2)
    board = Image.alpha_composite(board, hi)
    return board


def draw_grid(img):
    """19×19 격자 + 화점. 판 위에 직접 그린다."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    line_col = (58, 39, 22, 205)
    x0, y0 = sc(GX0), sc(GY0)
    x1, y1 = sc(GX0 + 18 * CELL), sc(GY0 + 18 * CELL)
    w_in = int(round(sc(1.15)))
    w_out = int(round(sc(1.55)))
    for i in range(19):
        w = w_out if i in (0, 18) else w_in
        x = x0 + i * sc(CELL)
        y = y0 + i * sc(CELL)
        d.line([(x, y0), (x, y1)], fill=line_col, width=w)
        d.line([(x0, y), (x1, y)], fill=line_col, width=w)
    r_star = sc(CELL * 0.105)
    for a in (3, 9, 15):
        for b in (3, 9, 15):
            cx = x0 + a * sc(CELL)
            cy = y0 + b * sc(CELL)
            d.ellipse([cx - r_star, cy - r_star, cx + r_star, cy + r_star], fill=(46, 31, 18, 225))
    return Image.alpha_composite(img, layer)


def stone_sprite(kind, radius_px, seed):
    """돌 하나 — 판판한 곡면음영 + 넓은 반사광(유리알 느낌을 덜어 낸다). radius_px 는 그리는 픽셀."""
    pad = 4
    n = int(radius_px * 2 + pad * 2)
    Y, X = np.mgrid[0:n, 0:n].astype(np.float32)
    cx = cy = n / 2.0 - 0.5
    u = (X - cx) / radius_px
    v = (Y - cy) / radius_px
    rr = np.sqrt(u * u + v * v)
    alpha = np.clip((1.0 - rr) * radius_px * 1.9 + 0.5, 0, 1)
    nz = np.sqrt(np.clip(1.0 - rr * rr, 0, 1))

    rng = np.random.RandomState(seed)
    # 곡면을 조금 눌러(구슬보다 납작한 돌) 음영을 완만하게
    kn = 0.58
    nx, ny = u * kn, v * kn
    nn = np.sqrt(nx * nx + ny * ny + nz * nz)
    lx = -0.44 + rng.uniform(-0.05, 0.05)
    ly = -0.50 + rng.uniform(-0.05, 0.05)
    lz = 0.74
    ln = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx, ly, lz = lx / ln, ly / ln, lz / ln
    diff = np.clip((nx * lx + ny * ly + nz * lz) / nn, 0, 1)

    # 넓고 부드러운 반사광(하프 벡터)
    hx, hy, hz = lx, ly, lz + 1.0
    hn = math.sqrt(hx * hx + hy * hy + hz * hz)
    hx, hy, hz = hx / hn, hy / hn, hz / hn
    spec = np.clip((nx * hx + ny * hy + nz * hz) / nn, 0, 1) ** 9.0

    # 반사광 덩어리(돌 윗면이 젖은 듯 밝게 뜨는 부분)
    sw = np.exp(-(((u + 0.26) ** 2) / 0.10 + ((v + 0.30) ** 2) / 0.10))

    # 가장자리 접지 그늘
    contact = np.clip((rr - 0.86) / 0.14, 0, 1) * 0.22

    if kind == "B":
        base = np.array([0.147, 0.154, 0.176], np.float32)
        shade = 0.30 + 0.72 * diff
        col = base * shade[..., None]
        col += spec[..., None] * np.array([0.30, 0.31, 0.34], np.float32)
        col += sw[..., None] * np.array([0.06, 0.06, 0.07], np.float32)
        col *= (1.0 - contact)[..., None]
        col = np.clip(col, 0.045, 1.0)
    else:
        base = np.array([0.955, 0.944, 0.916], np.float32)
        shade = 0.80 + 0.22 * diff
        col = base * shade[..., None]
        # 아래쪽 가장자리의 옅은 그늘(조개돌의 두께)
        col -= (np.clip(v * 0.75 + u * 0.25, 0, 1) ** 1.5 * np.clip((rr - 0.35) / 0.65, 0, 1) * 0.14)[..., None]
        col += spec[..., None] * np.array([0.20, 0.20, 0.19], np.float32)
        col += sw[..., None] * np.array([0.07, 0.07, 0.065], np.float32)
        col *= (1.0 - contact * 0.85)[..., None]
        col = np.clip(col, 0.30, 1.0)
        # 조개돌의 옅은 결(꽃무늬처럼 보이지 않게 아주 약하게)
        shell = smooth_noise(n, n, max(3, int(n / 5)), seed + 77)
        col *= (0.988 + 0.022 * shell)[..., None]

    # 아주 옅은 표면 얼룩
    tex = smooth_noise(n, n, max(3, int(n / 9)), seed + 41)
    col *= (0.975 + 0.05 * tex)[..., None]
    col = np.clip(col, 0, 1)
    arr = np.zeros((n, n, 4), np.uint8)
    arr[..., :3] = (col * 255).astype(np.uint8)
    arr[..., 3] = (alpha * (rr <= 1.001) * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def board_point(c, r):
    """(col 0~18 왼쪽부터, row 0~18 아래부터) 교차점의 최종 px 좌표"""
    return GX0 + c * CELL, GY0 + (18 - r) * CELL


def draw_stones(img, board_state):
    """1~77수를 정확한 교차점에 놓는다(+그림자)."""
    r_px = sc(STONE_R)
    variants = {
        "B": [stone_sprite("B", r_px, 100 + i) for i in range(5)],
        "W": [stone_sprite("W", r_px, 200 + i) for i in range(5)],
    }
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow)
    spots = []
    for r in range(19):
        for c in range(19):
            v = board_state[r][c]
            if not v:
                continue
            x, y = board_point(c, r)
            h = (c * 73 + r * 149) % 1000
            jx = ((h % 7) - 3) * 0.06      # ±0.18px
            jy = ((h // 7 % 7) - 3) * 0.06
            spots.append((v, x + jx, y + jy, h))
            sx, sy = sc(x + jx + 2.0), sc(y + jy + 3.0)
            rr = r_px * 1.0
            ds.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=(30, 18, 8, 105))
    shadow = shadow.filter(ImageFilter.GaussianBlur(sc(2.6)))
    img = Image.alpha_composite(img, shadow)
    for v, x, y, h in spots:
        kind = "B" if v == G4.BLACK else "W"
        spr = variants[kind][h % 5]
        big = h % 3
        if big == 1:
            spr = spr.resize((spr.width + 2, spr.height + 2), Image.LANCZOS)
        elif big == 2:
            spr = spr.resize((spr.width - 2, spr.height - 2), Image.LANCZOS)
        img.alpha_composite(spr, (int(round(sc(x) - spr.width / 2)), int(round(sc(y) - spr.height / 2))))
    return img


# ── 소품 ────────────────────────────────────────────────────────────────────
def prop_clock():
    """놋쇠 대국용 초시계(위에서 본 모습) — 문자판 두 개."""
    w, h = int(sc(212)), int(sc(136))
    S = 3  # 소품은 3배로 그려 줄인다
    img = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    Wp, Hp = w * S, h * S

    # 놋쇠 몸통 — 위아래 그라데이션
    body = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0))
    bd = np.zeros((Hp, Wp, 3), np.float32)
    Y = np.linspace(0, 1, Hp)[:, None, None]
    top = np.array([0.90, 0.76, 0.50], np.float32)
    mid = np.array([0.72, 0.56, 0.30], np.float32)
    bot = np.array([0.45, 0.33, 0.16], np.float32)
    t = np.clip(Y, 0, 1)
    grad = np.where(t < 0.42, top + (mid - top) * (t / 0.42), mid + (bot - mid) * ((t - 0.42) / 0.58))
    bd[:] = grad
    body = Image.fromarray((np.clip(bd, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")
    r = int(sc(9) * S)
    mask = Image.new("L", (Wp, Hp), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, Wp - 1, Hp - 1], radius=r, fill=255)
    body.putalpha(mask)
    img = Image.alpha_composite(img, body)
    d = ImageDraw.Draw(img)

    # 위쪽 손잡이 두 개(누르는 단추)
    for cxr in (0.24, 0.76):
        cx = Wp * cxr
        top_y = Hp * 0.085
        rr = sc(11) * S
        d.ellipse([cx - rr, top_y - rr * 0.8, cx + rr, top_y + rr * 0.9], fill=(150, 118, 60, 255))
        d.ellipse([cx - rr * 0.75, top_y - rr * 0.62, cx + rr * 0.75, top_y + rr * 0.55], fill=(214, 180, 108, 255))
        d.ellipse([cx - rr * 0.30, top_y - rr * 0.30, cx + rr * 0.20, top_y + rr * 0.15], fill=(245, 226, 176, 220))

    # 문자판 두 개
    dial_r = Wp * 0.196
    for cxr, hands in ((0.275, (10, 2)), (0.725, (35, 5))):
        cx, cy = Wp * cxr, Hp * 0.55
        # 놋쇠 테
        d.ellipse([cx - dial_r * 1.17, cy - dial_r * 1.17, cx + dial_r * 1.17, cy + dial_r * 1.17],
                  fill=(196, 160, 92, 255))
        d.ellipse([cx - dial_r * 1.10, cy - dial_r * 1.10, cx + dial_r * 1.10, cy + dial_r * 1.10],
                  fill=(122, 94, 48, 255))
        # 문자판
        d.ellipse([cx - dial_r, cy - dial_r, cx + dial_r, cy + dial_r], fill=(238, 228, 202, 255))
        d.ellipse([cx - dial_r * 0.94, cy - dial_r * 0.94, cx + dial_r * 0.94, cy + dial_r * 0.94],
                  fill=(247, 240, 218, 255))
        # 눈금
        for k in range(60):
            a = math.radians(k * 6 - 90)
            long = (k % 5 == 0)
            r1 = dial_r * (0.70 if long else 0.80)
            r2 = dial_r * 0.90
            d.line([(cx + math.cos(a) * r1, cy + math.sin(a) * r1),
                    (cx + math.cos(a) * r2, cy + math.sin(a) * r2)],
                   fill=(58, 44, 28, 230), width=int(sc(0.8) * S) if long else max(1, int(sc(0.45) * S)))
        # 바늘
        for ang, length, wd in ((hands[0], 0.62, 1.5), (hands[1], 0.42, 1.1)):
            a = math.radians(ang - 90)
            d.line([(cx, cy), (cx + math.cos(a) * dial_r * length, cy + math.sin(a) * dial_r * length)],
                   fill=(40, 32, 22, 255), width=max(1, int(sc(wd) * S)))
        pin = dial_r * 0.075
        d.ellipse([cx - pin, cy - pin, cx + pin, cy + pin], fill=(196, 160, 92, 255))
        # 유리 반사
        gl = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0))
        ImageDraw.Draw(gl).ellipse(
            [cx - dial_r * 0.92, cy - dial_r * 0.95, cx + dial_r * 0.15, cy - dial_r * 0.05],
            fill=(255, 255, 255, 30))
        img = Image.alpha_composite(img, gl)
        d = ImageDraw.Draw(img)

    # 몸통 테두리 하이라이트
    d.rounded_rectangle([0, 0, Wp - 1, Hp - 1], radius=r, outline=(255, 240, 200, 90), width=max(1, int(sc(1.2) * S)))

    # 놋쇠 살결
    arr = np.asarray(img, np.float32) / 255.0
    hs, ws = arr.shape[:2]
    tex = (smooth_noise(hs, ws, 60, 17) - 0.5) * 0.055
    tex2 = (smooth_noise(hs, ws, 240, 19) - 0.5) * 0.04
    arr[..., :3] = np.clip(arr[..., :3] * (1.0 + (tex + tex2)[..., None]), 0, 1)
    img = Image.fromarray((arr * 255).astype(np.uint8), "RGBA")
    img = img.rotate(-2.0, resample=Image.BICUBIC, expand=False)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, Wp - 1, Hp - 1], radius=r, outline=(72, 54, 26, 120), width=max(1, int(sc(0.8) * S)))

    img = img.resize((w, h), Image.LANCZOS)
    return img


def prop_sheet():
    """기보 기록지 겹 + 그 위의 검은 펜."""
    S = 3
    w, h = int(sc(230)), int(sc(300))
    Wp, Hp = w * S, h * S
    img = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    def sheet(dx, dy, rot, fill, alpha=255):
        lay = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        pad = int(sc(6) * S)
        ld.rectangle([pad + dx, pad + dy, Wp - pad + dx, Hp - pad + dy], fill=fill + (alpha,))
        return lay.rotate(rot, resample=Image.BICUBIC, center=(Wp / 2, Hp / 2))

    img = Image.alpha_composite(img, sheet(sc(5), sc(6), -7.5, (188, 172, 140), 255))
    img = Image.alpha_composite(img, sheet(sc(2), sc(3), -5.0, (214, 199, 166), 255))
    img = Image.alpha_composite(img, sheet(0, 0, -6.2, (233, 222, 194), 255))
    d = ImageDraw.Draw(img)

    # 격자(기보지) — 종이 안쪽에만
    paper = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0))
    pd = ImageDraw.Draw(paper)
    padx, pady = sc(30) * S, sc(34) * S
    gx0, gy0 = padx, pady
    gw, gh = Wp - padx * 2, Hp - pady * 2 - sc(26) * S
    step = gw / 18.0
    gl = (150, 132, 104, 120)
    for i in range(19):
        x = gx0 + i * step
        pd.line([(x, gy0), (x, gy0 + gh)], fill=gl, width=max(1, int(sc(0.35) * S)))
        y = gy0 + i * (gh / 18.0)
        pd.line([(gx0, y), (gx0 + gw, y)], fill=gl, width=max(1, int(sc(0.35) * S)))
    # 손글씨 표시 몇 개 + 78수 빨간 동그라미
    ink = (58, 62, 78, 210)
    for (ci, ri) in ((3, 15), (15, 15), (15, 3), (3, 3), (9, 9), (4, 16), (16, 4), (2, 14)):
        x = gx0 + ci * step
        y = gy0 + (18 - ri) * (gh / 18.0)
        rr = step * 0.34
        pd.ellipse([x - rr, y - rr, x + rr, y + rr], fill=ink)
    rx = gx0 + 10 * step
    ry = gy0 + (18 - 10) * (gh / 18.0)
    pd.ellipse([rx - step * 0.95, ry - step * 0.95, rx + step * 0.95, ry + step * 0.95],
               outline=(170, 60, 45, 225), width=max(2, int(sc(0.9) * S)))
    # 머리글 줄
    pd.line([(gx0, gy0 - sc(16) * S), (gx0 + gw * 0.72, gy0 - sc(16) * S)],
            fill=(120, 104, 80, 150), width=max(1, int(sc(0.6) * S)))
    paper = paper.rotate(-6.2, resample=Image.BICUBIC, center=(Wp / 2, Hp / 2))
    img = Image.alpha_composite(img, paper)
    d = ImageDraw.Draw(img)

    # 펜 (비스듬히 누운 검은 만년필)
    pen = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0))
    pdd = ImageDraw.Draw(pen)
    x0, y0 = Wp * 0.20, Hp * 0.30
    x1, y1 = Wp * 0.86, Hp * 0.66
    ddx, ddy = x1 - x0, y1 - y0
    L = math.hypot(ddx, ddy)
    ang = math.degrees(math.atan2(ddy, ddx))
    pw = sc(13) * S
    pdd.line([(x0, y0), (x1, y1)], fill=(28, 28, 32, 255), width=int(pw))
    # 캡·배럴 구분과 하이라이트
    pdd.line([(x0, y0), (x0 + ddx * 0.30, y0 + ddy * 0.30)], fill=(44, 44, 52, 255), width=int(pw))
    pdd.line([(x0 + ddx * 0.02, y0 + ddy * 0.02 - pw * 0.22),
              (x1 - ddx * 0.06, y1 - ddy * 0.06 - pw * 0.22)], fill=(150, 152, 162, 190),
             width=max(1, int(pw * 0.22)))
    # 펜촉
    nx, ny = x1 + ddx * 0.055, y1 + ddy * 0.055
    pdd.polygon([(x1, y1 - pw * 0.45), (x1, y1 + pw * 0.45), (nx, ny)], fill=(176, 168, 148, 255))
    pdd.polygon([(x1 - ddx * 0.02, y1 - ddy * 0.02 - pw * 0.42), (x1, y1 - pw * 0.45), (nx, ny)],
                fill=(206, 200, 182, 255))
    img = Image.alpha_composite(img, pen)

    img = img.resize((w, h), Image.LANCZOS)
    return img


def prop_bowl():
    """파란 유약 백돌 바구니(위에서 본 모습)."""
    d_size = int(sc(224))
    S = 3
    D = d_size * S
    img = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    Y, X = np.mgrid[0:D, 0:D].astype(np.float32)
    cx = cy = (D - 1) / 2.0
    u = (X - cx) / (D / 2.0)
    v = (Y - cy) / (D / 2.0)
    rr = np.sqrt(u * u + v * v)
    nz = np.sqrt(np.clip(1 - rr * rr, 0, 1))

    lx, ly, lz = -0.42, -0.50, 0.76
    ln = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx, ly, lz = lx / ln, ly / ln, lz / ln
    diff = np.clip(u * lx + v * ly + nz * lz, 0, 1)

    glaze = np.array([0.215, 0.315, 0.375], np.float32)
    body = 0.30 * glaze + glaze * (diff[..., None] ** 1.1) * 2.35
    # 유약 얼룩(파랑·회청 반점)
    speck = smooth_noise(D, D, 26, 91)
    speck2 = smooth_noise(D, D, 70, 93)
    body = body * (0.86 + 0.34 * speck[..., None]) * (0.94 + 0.12 * speck2[..., None])
    body += (np.clip(1 - ((u + 0.34) ** 2 * 3.0 + (v + 0.40) ** 2 * 3.2), 0, 1) ** 2)[..., None] * 0.16

    rim_out = 0.985
    alpha_body = np.clip((1.0 - rr / rim_out) * D * 0.5 + 0.5, 0, 1)
    arr = np.zeros((D, D, 4), np.uint8)
    arr[..., :3] = (np.clip(body, 0, 1) * 255).astype(np.uint8)
    arr[..., 3] = (alpha_body * 255).astype(np.uint8)
    img = Image.alpha_composite(img, Image.fromarray(arr, "RGBA"))

    # 안쪽 벽 — 바깥 테에서 안으로 꺾여 들어가는 부분
    wall_r = 0.855
    wall = np.zeros((D, D, 4), np.uint8)
    wall_in = rr <= wall_r
    shade = 0.55 + 0.45 * np.clip(1 - (rr / wall_r) ** 1.6, 0, 1)
    wcol = (glaze * 0.85) * shade[..., None]
    wall[..., :3] = (np.clip(wcol, 0, 1) * 255).astype(np.uint8)
    wall[..., 3] = (wall_in * 255).astype(np.uint8)
    img = Image.alpha_composite(img, Image.fromarray(wall, "RGBA"))

    # 바닥 그늘
    floor_r = 0.80
    fl = np.zeros((D, D, 4), np.uint8)
    fin = rr <= floor_r
    fsh = 0.30 + 0.35 * np.clip((v + u) * 0.5 + 0.5, 0, 1)
    fcol = np.array([0.075, 0.085, 0.095], np.float32) * fsh[..., None] * 2.6
    fl[..., :3] = (np.clip(fcol, 0, 1) * 255).astype(np.uint8)
    fl[..., 3] = (fin * 255).astype(np.uint8)
    img = Image.alpha_composite(img, Image.fromarray(fl, "RGBA"))

    # 담긴 백돌 — 벌집 모양으로 촘촘히
    rng = np.random.RandomState(5)
    rs = D * 0.0715
    spr = stone_sprite("W", rs, 777)
    row = 0
    y = cy - floor_r * D / 2 * 0.92
    while y <= cy + floor_r * D / 2 * 0.97:
        xs = cx - floor_r * D / 2 * 0.94 + (rs * 1.62 if row % 2 else 0.0)
        while xs <= cx + floor_r * D / 2 * 0.96:
            if math.hypot(xs - cx, y - cy) <= floor_r * D / 2 * 0.97:
                s2 = spr.resize((int(spr.width * rng.uniform(0.94, 1.06)),
                                 int(spr.height * rng.uniform(0.94, 1.06))), Image.LANCZOS)
                img.alpha_composite(s2, (int(xs + rng.uniform(-2, 2) * S - s2.width / 2),
                                         int(y + rng.uniform(-2, 2) * S - s2.height / 2)))
            xs += rs * 1.94
        y += rs * 1.70
        row += 1

    # 안쪽 벽이 돌 위에 드리우는 그늘
    sh = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    band = int(D * 0.075)
    for k in range(band, 0, -1):
        a = int(150 * (1 - k / band) ** 1.5)
        r = wall_r * D / 2 - k * 0.45
        sd.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(8, 10, 14, a), width=2)
    sh = sh.filter(ImageFilter.GaussianBlur(D * 0.008))
    img = Image.alpha_composite(img, sh)

    # 테두리 하이라이트
    d = ImageDraw.Draw(img)
    d.ellipse([D * 0.008, D * 0.008, D * 0.992, D * 0.992], outline=(206, 224, 232, 55),
              width=max(1, int(D * 0.006)))
    d.arc([D * 0.012, D * 0.012, D * 0.988, D * 0.988], 200, 320, fill=(226, 240, 246, 80),
          width=max(1, int(D * 0.010)))
    img = img.resize((d_size, d_size), Image.LANCZOS)
    return img


def paste_with_shadow(img, spr, center, offset=(3.0, 4.5), blur=4.0, alpha=110, spread=1.0):
    """소품 그림자 + 붙이기"""
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    a = np.asarray(spr.split()[-1], np.float32) / 255.0
    shp = Image.fromarray((a * alpha).astype(np.uint8), "L")
    shp = shp.resize((int(spr.width * spread), int(spr.height * spread)), Image.LANCZOS)
    black = Image.new("RGBA", shp.size, (24, 14, 6, 255))
    black.putalpha(shp)
    sh.alpha_composite(black, (int(round(sc(center[0]) + sc(offset[0]) - shp.width / 2)),
                               int(round(sc(center[1]) + sc(offset[1]) - shp.height / 2))))
    sh = sh.filter(ImageFilter.GaussianBlur(sc(blur)))
    img = Image.alpha_composite(img, sh)
    img.alpha_composite(spr, (int(round(sc(center[0]) - spr.width / 2)), int(round(sc(center[1]) - spr.height / 2))))
    return img


def lone_stone():
    """78수로 놓일 백돌 한 알 — 판 밖 책상 위."""
    r_px = sc(STONE_R)
    spr = stone_sprite("W", r_px, 314)
    return spr


def finish(img):
    """물감 느낌 마무리 — 종이 입자·따뜻한 기운·비네트."""
    img = img.filter(ImageFilter.GaussianBlur(sc(0.45)))
    arr = np.asarray(img.convert("RGB"), np.float32) / 255.0
    h, w = arr.shape[:2]
    # 종이 입자
    grain = smooth_noise(h, w, 320, 31)
    grain2 = smooth_noise(h, w, 90, 32)
    g = (grain - 0.5) * 0.055 + (grain2 - 0.5) * 0.035
    arr = arr * (1.0 + g[..., None])
    # 물감 얼룩(옅은 색 번짐)
    blot = smooth_noise(h, w, 7, 33)[..., None] - 0.5
    arr = arr + blot * 0.035 * np.array([1.0, 0.85, 0.6], np.float32)
    # 비네트
    vig = np.clip(radial(h, w, w * 0.5, h * 0.48, w * 0.80, h * 0.92, 2.4), 0, 1.6)
    arr = arr * (1.0 - 0.30 * vig)[..., None]
    # 창빛 — 왼쪽 위에서 비스듬히 드는 빛
    Yl, Xl = np.mgrid[0:h, 0:w].astype(np.float32)
    beam = np.clip(1.0 - ((Xl / w) * 0.55 + (Yl / h) * 0.85), 0, 1) ** 1.8
    arr = arr + beam[..., None] * np.array([0.055, 0.045, 0.028], np.float32)
    # 살짝 들어 올린 명암(물감의 옅은 바탕) + 따뜻한 색조
    arr = arr * 0.965 + 0.030
    arr = np.clip(arr, 0, 1) ** 0.97
    arr = arr * np.array([1.035, 1.0, 0.955], np.float32)
    arr = np.clip(arr, 0, 1)
    return Image.fromarray((arr * 255).astype(np.uint8), "RGB")


def main():
    board, last = G4.simulate(77)
    assert last[0] == 77 and last[1] == G4.BLACK, last
    # 78수 자리 검증: 비어 있고 양옆이 흑
    c78, r78 = 10, 10
    assert board.get(c78, r78) == G4.EMPTY
    assert board.get(c78 - 1, r78) == G4.BLACK and board.get(c78 + 1, r78) == G4.BLACK
    assert board.get(c78, r78 - 1) == G4.EMPTY and board.get(c78, r78 + 1) == G4.EMPTY

    img = make_desk()
    board_img = make_board()
    # 판 그림자
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    m = board_img.split()[-1]
    black = Image.new("RGBA", board_img.size, (20, 12, 4, 255))
    black.putalpha(m.point(lambda v: int(v * 0.45)))
    sh.alpha_composite(black, (int(sc(BOARD_X + 9)), int(sc(BOARD_Y + 13))))
    sh = sh.filter(ImageFilter.GaussianBlur(sc(11)))
    img = Image.alpha_composite(img, sh)
    img.alpha_composite(board_img, (int(sc(BOARD_X)), int(sc(BOARD_Y))))
    img = draw_grid(img)
    img = draw_stones(img, board.b)

    # 소품
    img = paste_with_shadow(img, prop_sheet(), SHEET_C, offset=(4.0, 6.0), blur=5.0, alpha=120)
    img = paste_with_shadow(img, prop_clock(), CLOCK_C, offset=(5.0, 7.0), blur=5.5, alpha=135)
    img = paste_with_shadow(img, prop_bowl(), BOWL_C, offset=(4.5, 6.5), blur=6.0, alpha=125)
    img = paste_with_shadow(img, lone_stone(), LONE_STONE_C, offset=(2.5, 3.5), blur=3.5, alpha=115)

    out = finish(img).resize((W, H), Image.LANCZOS)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    p = OUT_DIR / "p2.jpg"
    out.save(p, "JPEG", quality=90, optimize=True, progressive=True)
    print("saved", p, out.size, p.stat().st_size // 1024, "KB")

    # catalog.json 이 쓸 좌표
    def pct(x, y):
        return round(x / W * 100.0, 1), round(y / H * 100.0, 1)

    x78, y78 = board_point(c78, r78)
    layout = {
        "image": "themes/leesedol_alphago/p2.jpg",
        "aspect": [W, H],
        "board": {"x0": BOARD_X, "y0": BOARD_Y, "size": BOARD_SIZE, "cell": CELL,
                  "gridX0": GX0, "gridY0": GY0},
        "move78": {"col": c78, "row": r78, "px": [round(x78, 2), round(y78, 2)],
                   "pct": list(pct(x78, y78))},
        "items": {
            "match_clock": {"px": list(CLOCK_C), "pct": list(pct(*CLOCK_C))},
            "score_sheet": {"px": list(SHEET_C), "pct": list(pct(*SHEET_C))},
            "stone_bowl": {"px": list(BOWL_C), "pct": list(pct(*BOWL_C))},
            "white_78": {"px": list(LONE_STONE_C), "pct": list(pct(*LONE_STONE_C))},
        },
    }
    (OUT_DIR / "p2_layout.json").write_text(json.dumps(layout, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(layout, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
