#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《비 오는 밤의 앙코르》 뮤직비디오 테마 그림(p1.jpg·p2.jpg, 1280×853)을 그린다.

이미지 생성 크레딧이 없을 때를 위한 자체 렌더러다.
HTML(SVG)로 장면을 그리고 Playwright(Chromium)로 캡처한 뒤 JPG 로 저장한다.

  LD_LIBRARY_PATH=/workspace/chromium-libs/usr/lib/x86_64-linux-gnu python3 render_mv_rainy_stage.py
"""
import math
import pathlib
import random

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "themes" / "mv_rainy_stage"
W, H = 1280, 853

DEFS_COMMON = """
<filter id="glow" x="-80%" y="-80%" width="260%" height="260%">
  <feGaussianBlur stdDeviation="6" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="glowBig" x="-120%" y="-120%" width="340%" height="340%">
  <feGaussianBlur stdDeviation="16" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="blur9"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="blur18"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="rough" x="-6%" y="-6%" width="112%" height="112%">
  <feTurbulence type="fractalNoise" baseFrequency="0.011" numOctaves="2" seed="7" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="10" xChannelSelector="R" yChannelSelector="G"/>
</filter>
<filter id="rough2" x="-6%" y="-6%" width="112%" height="112%">
  <feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="11" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="6" xChannelSelector="R" yChannelSelector="G"/>
</filter>
<filter id="paper">
  <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="4"/>
  <feColorMatrix type="saturate" values="0"/>
</filter>
<filter id="wash">
  <feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="3" seed="9"/>
  <feColorMatrix type="saturate" values="0"/>
</filter>
<radialGradient id="vignette" cx="0.5" cy="0.48" r="0.75">
  <stop offset="0.55" stop-color="#000000" stop-opacity="0"/>
  <stop offset="1" stop-color="#02030c" stop-opacity="0.62"/>
</radialGradient>
"""


def grain(w=W, h=H):
    return (
        f'<rect width="{w}" height="{h}" filter="url(#wash)" opacity="0.16" '
        f'style="mix-blend-mode:overlay"/>'
        f'<rect width="{w}" height="{h}" filter="url(#paper)" opacity="0.13" '
        f'style="mix-blend-mode:soft-light"/>'
        f'<rect width="{w}" height="{h}" fill="url(#vignette)"/>'
    )


# ----------------------------------------------------------------------------
# 1쪽 — 비 오는 밤, 네온 거리와 가로등 아래 버스킹 코너
# ----------------------------------------------------------------------------
def build_p1():
    rnd = random.Random(20261216)
    parts = []
    parts.append(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>{DEFS_COMMON}
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#060a1f"/><stop offset="0.5" stop-color="#171043"/>
  <stop offset="0.72" stop-color="#3a1f56"/><stop offset="0.82" stop-color="#221740"/>
</linearGradient>
<linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#1b1c44"/><stop offset="0.45" stop-color="#12132f"/>
  <stop offset="1" stop-color="#070915"/>
</linearGradient>
<radialGradient id="lampGlow" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="#fff6cf" stop-opacity="0.95"/>
  <stop offset="0.22" stop-color="#ffd47a" stop-opacity="0.55"/>
  <stop offset="0.55" stop-color="#ffb347" stop-opacity="0.18"/>
  <stop offset="1" stop-color="#ff9e2e" stop-opacity="0"/>
</radialGradient>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#ffe6a6" stop-opacity="0.55"/>
  <stop offset="1" stop-color="#ffd27a" stop-opacity="0.02"/>
</linearGradient>
<radialGradient id="puddle" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="#7a5bd0" stop-opacity="0.45"/>
  <stop offset="1" stop-color="#2a2350" stop-opacity="0"/>
</radialGradient>
<linearGradient id="wood" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#e6a65e"/><stop offset="0.5" stop-color="#b96d2e"/>
  <stop offset="1" stop-color="#7a3f17"/>
</linearGradient>
<linearGradient id="neckGrad" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#6b3b1d"/><stop offset="0.5" stop-color="#4a2711"/>
  <stop offset="1" stop-color="#2a1409"/>
</linearGradient>
<linearGradient id="plush" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#b13a56"/><stop offset="1" stop-color="#4a0f22"/>
</linearGradient>
<linearGradient id="umbo" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#ff5a63"/><stop offset="0.5" stop-color="#d92b3c"/>
  <stop offset="1" stop-color="#8f1322"/>
</linearGradient>
<pattern id="bricks" width="56" height="26" patternUnits="userSpaceOnUse">
  <path d="M0 0 H56 M0 26 H56 M0 13 H56 M28 0 V13 M0 13 V26 M56 13 V26"
        stroke="#1c0a14" stroke-width="2" opacity="0.55"/>
</pattern>
</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>''')

    # --- 먼 배경 빌딩 실루엣 + 불 켜진 창 ---
    x = -20
    while x < W + 40:
        bw = rnd.randint(70, 130)
        bh = rnd.randint(140, 330)
        top = 560 - bh
        shade = rnd.choice(["#141238", "#110f30", "#191646", "#0d0c27"])
        parts.append(f'<rect x="{x}" y="{top}" width="{bw}" height="{bh + 20}" fill="{shade}" filter="url(#rough)"/>')
        for wy in range(top + 18, 520, 26):
            for wx in range(x + 10, x + bw - 10, 20):
                if rnd.random() < 0.28:
                    c = rnd.choice(["#ffd27a", "#ffe9b0", "#8fe0ff", "#ff9fd8"])
                    parts.append(f'<rect x="{wx}" y="{wy}" width="8" height="11" fill="{c}" opacity="{rnd.uniform(0.35, 0.8):.2f}"/>')
        x += bw + rnd.randint(0, 8)
    # 먼 네온 번짐
    parts.append('<circle cx="640" cy="420" r="120" fill="#ff5fb0" opacity="0.22" filter="url(#blur18)"/>')
    parts.append('<circle cx="720" cy="470" r="90" fill="#5fd8ff" opacity="0.18" filter="url(#blur18)"/>')

    # --- 오른쪽 벽돌 건물 ---
    parts.append('<rect x="790" y="0" width="500" height="585" fill="#3c1b2c" filter="url(#rough)"/>')
    parts.append('<rect x="790" y="0" width="500" height="585" fill="url(#bricks)" opacity="0.5"/>')
    parts.append('<rect x="790" y="0" width="500" height="585" fill="url(#sky)" opacity="0.18"/>')
    # 옥상 처마
    parts.append('<rect x="780" y="0" width="510" height="18" fill="#1a0d18"/>')
    # 불 켜진 창문
    parts.append('<rect x="870" y="285" width="96" height="128" rx="4" fill="#1a0c14" stroke="#7a4a3a" stroke-width="5"/>')
    parts.append('<rect x="877" y="292" width="82" height="114" fill="#ffcf85" opacity="0.85"/>')
    parts.append('<path d="M918 292 V406 M877 349 H959" stroke="#4a2418" stroke-width="5"/>')
    parts.append('<rect x="877" y="292" width="82" height="114" fill="#ff9d3c" opacity="0.2"/>')
    # 배수관
    parts.append('<rect x="820" y="18" width="10" height="560" fill="#120a12" opacity="0.8"/>')

    # --- 왼쪽 건물 ---
    parts.append('<rect x="0" y="0" width="205" height="590" fill="#0e1230" filter="url(#rough)"/>')
    parts.append('<rect x="0" y="0" width="205" height="590" fill="#1b2550" opacity="0.25"/>')
    parts.append('<rect x="18" y="70" width="150" height="120" rx="6" fill="#0a0d22" stroke="#2c3a66" stroke-width="4"/>')
    parts.append('<rect x="26" y="78" width="134" height="104" fill="#16305a" opacity="0.65"/>')
    # 쇼윈도 불빛
    parts.append('<rect x="26" y="78" width="134" height="104" fill="#5ad0ff" opacity="0.12"/>')
    # 왼쪽 세로 네온사인 (음표)
    parts.append('''<g filter="url(#glow)">
<rect x="30" y="230" width="56" height="150" rx="10" fill="none" stroke="#67e8ff" stroke-width="5"/>
<path d="M70 268 V235 L52 244 V281" fill="none" stroke="#67e8ff" stroke-width="5" stroke-linecap="round"/>
<circle cx="47" cy="285" r="8" fill="#67e8ff"/><circle cx="65" cy="276" r="8" fill="#67e8ff"/>
</g>''')
    # 처마 전구줄
    parts.append('<path d="M205 92 Q500 140 790 86" fill="none" stroke="#0b0c1c" stroke-width="2"/>')
    for t in range(1, 14):
        u = t / 14
        bx = 205 + (790 - 205) * u
        by = 92 + 48 * 4 * u * (1 - u) * 0.9 - 4 * u * (1 - u) * 48 + 0
        by = 92 + (140 - 92) * math.sin(math.pi * u) * 0.95
        c = ["#ffd67a", "#ffa3d9", "#8ee7ff"][t % 3]
        parts.append(f'<circle cx="{bx:.1f}" cy="{by + 6:.1f}" r="12" fill="{c}" opacity="0.25" filter="url(#blur4)"/>')
        parts.append(f'<circle cx="{bx:.1f}" cy="{by + 6:.1f}" r="4.2" fill="{c}"/>')

    # --- 바닥 ---
    parts.append('<rect x="0" y="565" width="1280" height="288" fill="url(#ground)"/>')
    parts.append('<path d="M0 640 Q640 618 1280 640" fill="none" stroke="#5964a8" stroke-width="2" opacity="0.28"/>')
    parts.append('<path d="M0 714 Q640 690 1280 714" fill="none" stroke="#5964a8" stroke-width="2" opacity="0.2"/>')
    parts.append('<path d="M0 802 Q640 776 1280 802" fill="none" stroke="#5964a8" stroke-width="2" opacity="0.16"/>')
    # 네온 반사 줄무늬
    for cx, c, w in [(620, "#ff5fb0", 46), (700, "#5fd8ff", 30), (120, "#5fd8ff", 34),
                     (150, "#ff8ad4", 24), (360, "#ffcc70", 90), (1090, "#ffd76a", 40)]:
        parts.append(f'<rect x="{cx - w / 2}" y="580" width="{w}" height="250" fill="{c}" opacity="0.16" filter="url(#blur18)"/>')
    # 웅덩이
    parts.append('<ellipse cx="450" cy="800" rx="230" ry="42" fill="url(#puddle)"/>')
    parts.append('<ellipse cx="1020" cy="760" rx="160" ry="30" fill="url(#puddle)" opacity="0.7"/>')
    parts.append('<ellipse cx="420" cy="742" rx="110" ry="16" fill="none" stroke="#a9b6ff" stroke-width="1.5" opacity="0.25"/>')
    parts.append('<ellipse cx="455" cy="752" rx="52" ry="8" fill="none" stroke="#c7d2ff" stroke-width="1.5" opacity="0.3"/>')

    # --- 가로등 불빛(뒤에 깔리는 큰 빛무리) ---
    parts.append('<circle cx="330" cy="175" r="310" fill="url(#lampGlow)" style="mix-blend-mode:screen"/>')
    parts.append('<ellipse cx="360" cy="668" rx="290" ry="64" fill="#ffc86a" opacity="0.26" filter="url(#blur18)"/>')
    parts.append('<polygon points="306,150 356,150 585,665 135,665" fill="url(#cone)" opacity="0.5" filter="url(#blur9)"/>')

    # --- 가로등 기둥 ---
    parts.append('<path d="M262 600 V196 Q262 146 314 146 L332 146" fill="none" stroke="#0a0c1a" stroke-width="11" stroke-linecap="round"/>')
    parts.append('<path d="M259 600 V196 Q259 143 314 143 L332 143" fill="none" stroke="#3a4368" stroke-width="2" opacity="0.6"/>')
    parts.append('<path d="M242 600 H284 L292 620 H234 Z" fill="#0a0c1a"/>')
    parts.append('<path d="M308 118 H352 L364 152 H296 Z" fill="#141731" stroke="#2d3358" stroke-width="2"/>')
    parts.append('<ellipse cx="330" cy="154" rx="16" ry="9" fill="#fff7d6" filter="url(#glow)"/>')
    parts.append('<ellipse cx="330" cy="154" rx="9" ry="5" fill="#ffffff"/>')

    # --- 낮은 벽돌 단(플랜터) + 카세트 테이프 ---
    parts.append('<g filter="url(#rough2)">')
    parts.append('<polygon points="792,566 1056,566 1072,588 776,588" fill="#7c3d49"/>')
    parts.append('<rect x="776" y="588" width="296" height="70" rx="4" fill="#53252f"/>')
    parts.append('<rect x="776" y="588" width="296" height="70" rx="4" fill="url(#bricks)" opacity="0.55"/>')
    parts.append('<path d="M776 590 H1072" stroke="#c07a80" stroke-width="3" opacity="0.6"/>')
    parts.append('</g>')
    parts.append('<g transform="translate(905 542) rotate(-8)">')
    parts.append('<ellipse cx="0" cy="30" rx="46" ry="8" fill="#0a0610" opacity="0.55"/>')
    parts.append('<rect x="-42" y="-28" width="84" height="54" rx="7" fill="#23232d" stroke="#9a9cb4" stroke-width="2.5"/>')
    parts.append('<rect x="-34" y="-21" width="68" height="27" rx="3" fill="#f7efd8"/>')
    parts.append('<rect x="-34" y="-21" width="68" height="6" rx="3" fill="#e0793c"/>')
    parts.append('<circle cx="-17" cy="-5" r="8.5" fill="#1b1b23" stroke="#e4dcc4" stroke-width="1.8"/>')
    parts.append('<circle cx="17" cy="-5" r="8.5" fill="#1b1b23" stroke="#e4dcc4" stroke-width="1.8"/>')
    parts.append('<circle cx="-17" cy="-5" r="3" fill="#f7efd8"/><circle cx="17" cy="-5" r="3" fill="#f7efd8"/>')
    parts.append('<rect x="-6" y="-11" width="12" height="12" rx="2" fill="#2b2b36"/>')
    parts.append('<path d="M-22 20 H22 L17 26 H-17 Z" fill="#3a3a48"/>')
    parts.append('<circle cx="-26" cy="12" r="2" fill="#f7efd8"/><circle cx="26" cy="12" r="2" fill="#f7efd8"/>')
    parts.append('</g>')

    # --- 나무 의자 + 어쿠스틱 기타 ---
    parts.append('<g>')
    parts.append('<ellipse cx="345" cy="612" rx="82" ry="14" fill="#05050e" opacity="0.5"/>')
    # 의자 다리
    parts.append('<path d="M298 516 L292 600 M386 516 L392 600 M342 520 L342 606" stroke="#3d2110" stroke-width="8" stroke-linecap="round"/>')
    parts.append('<path d="M300 560 Q342 572 384 560" fill="none" stroke="#3d2110" stroke-width="6"/>')
    # 의자 좌판
    parts.append('<ellipse cx="342" cy="506" rx="58" ry="16" fill="#2f190c"/>')
    parts.append('<ellipse cx="342" cy="500" rx="58" ry="16" fill="#7b4524"/>')
    parts.append('<ellipse cx="342" cy="498" rx="52" ry="11" fill="#a56a3a" opacity="0.65"/>')
    parts.append('</g>')

    # 기타 (의자에 기대어 세워 둔 모습)
    parts.append('<g transform="translate(348 548) rotate(14)">')
    parts.append('<path d="M0 -80 C28 -80 44 -62 42 -38 C40 -20 30 -12 28 -4 C26 6 40 14 46 36 C54 66 33 92 0 92 C-33 92 -54 66 -46 36 C-40 14 -26 6 -28 -4 C-30 -12 -40 -20 -42 -38 C-44 -62 -28 -80 0 -80 Z" fill="url(#wood)" stroke="#3a1c0c" stroke-width="2.6"/>')
    parts.append('<path d="M0 -73 C24 -73 37 -58 35 -38 C33 -22 25 -14 23 -5 C21 6 34 15 39 36 C46 62 28 85 0 85 C-28 85 -46 62 -39 36 C-34 15 -21 6 -23 -5 C-25 -14 -33 -22 -35 -38 C-37 -58 -24 -73 0 -73 Z" fill="none" stroke="#ffe1aa" stroke-width="2" opacity="0.45"/>')
    parts.append('<rect x="-8" y="-218" width="16" height="152" fill="url(#neckGrad)" stroke="#24110a" stroke-width="1.5"/>')
    for fy in range(-202, -75, 18):
        parts.append(f'<path d="M-8 {fy} H8" stroke="#c9a26a" stroke-width="1.2" opacity="0.6"/>')
    parts.append('<path d="M-16 -252 Q-18 -262 -8 -262 H8 Q18 -262 16 -252 L14 -216 H-14 Z" fill="#3a1e0e" stroke="#170b06" stroke-width="1.8"/>')
    for px, py in [(-22, -244), (22, -244), (-22, -228), (22, -228)]:
        parts.append(f'<circle cx="{px}" cy="{py}" r="4" fill="#dcd3bd" stroke="#5a4a34" stroke-width="1"/>')
    parts.append('<circle cx="0" cy="-12" r="17.5" fill="#140a06" stroke="#f6d79c" stroke-width="2.6"/>')
    parts.append('<circle cx="0" cy="-12" r="13" fill="none" stroke="#c99a57" stroke-width="1.2" opacity="0.8"/>')
    parts.append('<path d="M14 4 Q26 12 30 34 Q34 54 26 62 Q18 46 16 22 Z" fill="#3a1c0e" opacity="0.75"/>')
    parts.append('<rect x="-21" y="50" width="42" height="9" rx="3" fill="#3b1e0f"/>')
    for sx in (-9, -3, 3, 9):
        parts.append(f'<path d="M{sx} -214 L{sx * 1.7:.1f} 52" stroke="#f8efd9" stroke-width="1" opacity="0.65"/>')
    parts.append('</g>')

    # --- 열린 기타 케이스 + 동전 ---
    parts.append('<g transform="translate(482 716) rotate(-5)">')
    parts.append('<ellipse cx="0" cy="16" rx="108" ry="58" fill="#05050c" opacity="0.55"/>')
    parts.append('<path d="M-92 -40 Q-96 -78 -52 -84 Q0 -108 52 -84 Q96 -78 92 -40 Q0 -58 -92 -40 Z" fill="#3b2418" stroke="#d9b26a" stroke-width="3"/>')
    parts.append('<path d="M-96 -24 Q-102 -56 -62 -60 L62 -60 Q102 -56 96 -24 L96 24 Q102 52 62 54 L-62 54 Q-102 52 -96 24 Z" fill="#2b1a13" stroke="#e0b96f" stroke-width="3.5"/>')
    parts.append('<path d="M-84 -22 Q-88 -46 -56 -48 L56 -48 Q88 -46 84 -22 L84 22 Q88 42 56 44 L-56 44 Q-88 42 -84 22 Z" fill="url(#plush)"/>')
    for cx, cy, rr in [(-34, 6, 8), (-16, 20, 7.5), (0, 4, 8.5), (20, 22, 7), (36, 8, 8), (-2, 28, 6)]:
        parts.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rr}" ry="{rr * 0.82:.1f}" fill="#ffd35e" stroke="#b07a1e" stroke-width="1.5"/>')
        parts.append(f'<ellipse cx="{cx - 2:.1f}" cy="{cy - 2:.1f}" rx="{rr * 0.45:.1f}" ry="{rr * 0.3:.1f}" fill="#fff3b5" opacity="0.8"/>')
    parts.append('</g>')

    # --- 접은 빨간 우산 ---
    parts.append('<g transform="translate(592 704) rotate(7)">')
    parts.append('<ellipse cx="0" cy="86" rx="34" ry="8" fill="#05050c" opacity="0.5"/>')
    parts.append('<path d="M0 -102 Q0 -124 16 -124 Q32 -124 32 -104" fill="none" stroke="#8a5528" stroke-width="6" stroke-linecap="round"/>')
    parts.append('<path d="M0 -100 V84" stroke="#c8b48c" stroke-width="3"/>')
    parts.append('<path d="M-13 -86 Q-20 -20 -7 60 L-1 74 Q8 40 9 -10 Q10 -55 12 -86 Q0 -92 -13 -86 Z" fill="url(#umbo)" stroke="#560b17" stroke-width="2"/>')
    parts.append('<path d="M-5 -82 Q-4 0 0 62 M4 -82 Q4 -10 2 40" fill="none" stroke="#7e1120" stroke-width="1.8" opacity="0.7"/>')
    parts.append('<path d="M-12 16 Q0 22 10 15 L9 25 Q0 31 -11 26 Z" fill="#2e2118"/>')
    parts.append('<rect x="-2.5" y="72" width="5" height="14" rx="2" fill="#d8d2c0"/>')
    parts.append('</g>')

    # --- 장식 소품(방해물): 화분 · 우편함 ---
    parts.append('<g transform="translate(140 585)">')
    parts.append('<path d="M-28 0 L28 0 L21 46 L-21 46 Z" fill="#6b3a2a" stroke="#2a130c" stroke-width="2"/>')
    for ang, ln in [(-50, 62), (-25, 80), (0, 88), (25, 78), (52, 60)]:
        rad = math.radians(ang - 90)
        ex, ey = math.cos(rad) * ln, math.sin(rad) * ln
        parts.append(f'<path d="M0 0 Q{ex * 0.4:.1f} {ey * 0.7:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="#2e7a52" stroke-width="4" stroke-linecap="round"/>')
        parts.append(f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="12" ry="6" fill="#3fa06a" transform="rotate({ang} {ex:.1f} {ey:.1f})"/>')
    parts.append('</g>')
    parts.append('<g transform="translate(1175 640)">')
    parts.append('<rect x="-30" y="-34" width="60" height="86" rx="6" fill="#8d2c3a" stroke="#3a0f18" stroke-width="3"/>')
    parts.append('<path d="M-34 -34 Q0 -68 34 -34 Z" fill="#a73a48" stroke="#3a0f18" stroke-width="3"/>')
    parts.append('<rect x="-22" y="-6" width="44" height="6" rx="2" fill="#3a0f18"/>')
    parts.append('<rect x="-2" y="44" width="4" height="50" fill="#26101a"/>')
    parts.append('</g>')

    # --- 비 ---
    for _ in range(230):
        rx = rnd.uniform(-30, W + 30)
        ry = rnd.uniform(-40, H)
        ln = rnd.uniform(22, 46)
        op = rnd.uniform(0.07, 0.3)
        parts.append(f'<path d="M{rx:.1f} {ry:.1f} l{-ln * 0.24:.1f} {ln:.1f}" stroke="#d7e6ff" stroke-width="{rnd.choice([1, 1.2, 1.6])}" opacity="{op:.2f}" stroke-linecap="round"/>')
    # 빗방울 튀김
    for _ in range(26):
        sx, sy = rnd.uniform(60, 1240), rnd.uniform(690, 840)
        parts.append(f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="{rnd.uniform(5, 14):.1f}" ry="{rnd.uniform(1.5, 3):.1f}" fill="none" stroke="#cfe0ff" stroke-width="1.2" opacity="{rnd.uniform(0.12, 0.3):.2f}"/>')
    # 보케
    for _ in range(34):
        bx, by = rnd.uniform(0, W), rnd.uniform(80, 760)
        br = rnd.uniform(5, 22)
        c = rnd.choice(["#ff7bd5", "#7fe3ff", "#ffd76a", "#b99bff", "#ffa25c"])
        parts.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{br:.1f}" fill="{c}" opacity="{rnd.uniform(0.05, 0.16):.2f}" filter="url(#blur4)"/>')

    parts.append(grain())
    parts.append('</svg>')
    return "\n".join(parts)


# ----------------------------------------------------------------------------
# 2쪽 — 스포트라이트가 켜진 콘서트 무대, 앙코르
# ----------------------------------------------------------------------------
def build_p2():
    rnd = random.Random(20261217)
    parts = []
    parts.append(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>{DEFS_COMMON}
<linearGradient id="bg2" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#06061c"/><stop offset="0.45" stop-color="#160c3a"/>
  <stop offset="0.72" stop-color="#2a1248"/><stop offset="1" stop-color="#0b0920"/>
</linearGradient>
<linearGradient id="cone2" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#fff0bc" stop-opacity="0.72"/>
  <stop offset="0.45" stop-color="#ffdd8e" stop-opacity="0.3"/>
  <stop offset="1" stop-color="#ffcf7a" stop-opacity="0.03"/>
</linearGradient>
<radialGradient id="spotBloom" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="#fff8d8" stop-opacity="0.95"/>
  <stop offset="0.3" stop-color="#ffe08a" stop-opacity="0.5"/>
  <stop offset="1" stop-color="#ffc04a" stop-opacity="0"/>
</radialGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#3a2318"/><stop offset="0.5" stop-color="#5a3620"/>
  <stop offset="1" stop-color="#26140e"/>
</linearGradient>
<radialGradient id="floorPool" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="#ffe3a0" stop-opacity="0.55"/>
  <stop offset="1" stop-color="#ffd27a" stop-opacity="0"/>
</radialGradient>
<linearGradient id="curtainL" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#2e0716"/><stop offset="0.25" stop-color="#6e1230"/>
  <stop offset="0.5" stop-color="#3c0a1e"/><stop offset="0.75" stop-color="#7a1638"/>
  <stop offset="1" stop-color="#2a0614"/>
</linearGradient>
<linearGradient id="curtainR" x1="1" y1="0" x2="0" y2="0">
  <stop offset="0" stop-color="#2e0716"/><stop offset="0.25" stop-color="#6e1230"/>
  <stop offset="0.5" stop-color="#3c0a1e"/><stop offset="0.75" stop-color="#7a1638"/>
  <stop offset="1" stop-color="#2a0614"/>
</linearGradient>
<linearGradient id="chrome" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#3f4760"/><stop offset="0.35" stop-color="#eef2fb"/>
  <stop offset="0.6" stop-color="#9aa4bd"/><stop offset="1" stop-color="#333a52"/>
</linearGradient>
<linearGradient id="piano" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#3a3048"/><stop offset="0.35" stop-color="#171324"/>
  <stop offset="1" stop-color="#07060e"/>
</linearGradient>
<linearGradient id="lidInner" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#8a5a3a"/><stop offset="0.45" stop-color="#43202e"/>
  <stop offset="1" stop-color="#1a0d1f"/>
</linearGradient>
<linearGradient id="wood2" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#a8683a"/><stop offset="1" stop-color="#4a2513"/>
</linearGradient>
<filter id="textGlow" x="-80%" y="-80%" width="260%" height="260%">
  <feGaussianBlur stdDeviation="10" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg2)"/>
<circle cx="250" cy="240" r="180" fill="#3d2a8a" opacity="0.3" filter="url(#blur18)"/>
<circle cx="1040" cy="220" r="190" fill="#5a2a8a" opacity="0.3" filter="url(#blur18)"/>''')

    # --- 무대 위 조명 트러스 ---
    parts.append('<rect x="90" y="112" width="1100" height="6" fill="#20233a"/>')
    parts.append('<rect x="90" y="146" width="1100" height="6" fill="#20233a"/>')
    for tx in range(100, 1190, 44):
        parts.append(f'<path d="M{tx} 112 L{tx + 44} 146 M{tx + 44} 112 L{tx} 146" stroke="#2a2e4c" stroke-width="2.5" opacity="0.8"/>')
    for lx in range(140, 1160, 150):
        if abs(lx - 640) < 80:
            continue
        parts.append(f'<rect x="{lx - 12}" y="118" width="24" height="30" rx="4" fill="#101223"/>')
        parts.append(f'<circle cx="{lx}" cy="146" r="6" fill="#6b74a8" opacity="0.5"/>')

    # --- 좌우 커튼 ---
    parts.append('<path d="M0 0 H170 Q150 200 175 420 Q150 610 190 760 H0 Z" fill="url(#curtainL)"/>')
    for i in range(7):
        px = 12 + i * 22
        parts.append(f'<path d="M{px} 0 Q{px + 18} 240 {px + 4} 480 Q{px + 20} 640 {px} 760" fill="none" stroke="#1f040e" stroke-width="7" opacity="0.5"/>')
    parts.append('<path d="M130 430 Q150 470 185 468" fill="none" stroke="#d8a84a" stroke-width="9" opacity="0.85"/>')
    parts.append('<path d="M1110 0 H1280 V760 H1090 Q1130 610 1105 420 Q1130 200 1110 0 Z" fill="url(#curtainR)"/>')
    for i in range(7):
        px = 1120 + i * 22
        parts.append(f'<path d="M{px} 0 Q{px - 18} 240 {px - 4} 480 Q{px - 20} 640 {px} 760" fill="none" stroke="#1f040e" stroke-width="7" opacity="0.5"/>')
    parts.append('<path d="M1150 430 Q1130 470 1095 468" fill="none" stroke="#d8a84a" stroke-width="9" opacity="0.85"/>')

    # --- 무대 바닥 ---
    parts.append('<polygon points="0,588 1280,588 1280,762 0,762" fill="url(#floor)"/>')
    for fy in [620, 660, 700, 742]:
        parts.append(f'<path d="M0 {fy} H1280" stroke="#1c0d08" stroke-width="2.5" opacity="0.55"/>')
    for fx in range(100, 1280, 160):
        parts.append(f'<path d="M{fx} 588 L{fx - 30} 762" stroke="#1c0d08" stroke-width="2" opacity="0.35"/>')
    parts.append('<ellipse cx="640" cy="690" rx="330" ry="56" fill="url(#floorPool)"/>')
    parts.append('<rect x="0" y="748" width="1280" height="18" fill="#1a0c0a"/>')
    parts.append('<rect x="0" y="748" width="1280" height="3" fill="#d4a24a" opacity="0.6"/>')

    # --- 스포트라이트 빛줄기 ---
    parts.append('<polygon points="590,86 690,86 955,660 325,660" fill="url(#cone2)" filter="url(#blur9)" style="mix-blend-mode:screen"/>')
    parts.append('<polygon points="612,86 668,86 780,650 500,650" fill="url(#cone2)" opacity="0.55" filter="url(#blur9)" style="mix-blend-mode:screen"/>')
    parts.append('<circle cx="640" cy="80" r="150" fill="url(#spotBloom)" style="mix-blend-mode:screen"/>')

    # --- 무대 중앙 빈 마이크 스탠드 (드래그 목표) ---
    parts.append('<ellipse cx="640" cy="706" rx="52" ry="10" fill="#04040a" opacity="0.55"/>')
    parts.append('<ellipse cx="640" cy="702" rx="44" ry="9" fill="url(#chrome)" stroke="#232840" stroke-width="2"/>')
    parts.append('<rect x="636.5" y="452" width="7" height="252" fill="url(#chrome)"/>')
    parts.append('<rect x="628" y="560" width="24" height="12" rx="4" fill="#3b435c"/>')
    parts.append('<path d="M624 444 Q624 470 640 470 Q656 470 656 444" fill="none" stroke="#c8d0e4" stroke-width="5" stroke-linecap="round"/>')
    parts.append('<circle cx="640" cy="440" r="5" fill="#d8dff0"/>')
    parts.append('<ellipse cx="640" cy="454" rx="20" ry="4" fill="#0a0a14" opacity="0.4"/>')

    # --- 왼쪽 나무 의자 + 은빛 빈티지 마이크 (드래그 대상) ---
    parts.append('<g transform="translate(212 592)">')
    parts.append('<ellipse cx="0" cy="98" rx="72" ry="12" fill="#04040a" opacity="0.55"/>')
    parts.append('<path d="M-38 22 L-42 100 M38 22 L42 100 M0 26 L0 104" stroke="#3a1e0f" stroke-width="8" stroke-linecap="round"/>')
    parts.append('<path d="M-38 66 Q0 78 38 66" fill="none" stroke="#3a1e0f" stroke-width="6"/>')
    parts.append('<ellipse cx="0" cy="18" rx="58" ry="15" fill="#2c160a"/>')
    parts.append('<ellipse cx="0" cy="12" rx="58" ry="15" fill="url(#wood2)"/>')
    parts.append('<ellipse cx="0" cy="10" rx="52" ry="10" fill="#c78a55" opacity="0.45"/>')
    parts.append('</g>')
    parts.append('<g transform="translate(224 588) rotate(-18)">')
    parts.append('<ellipse cx="-4" cy="16" rx="42" ry="6" fill="#0a0610" opacity="0.45"/>')
    parts.append('<rect x="18" y="-11" width="74" height="21" rx="9" fill="url(#chrome)" stroke="#232840" stroke-width="2"/>')
    parts.append('<rect x="34" y="-11" width="8" height="21" fill="#2a3050"/>')
    parts.append('<circle cx="-6" cy="0" r="23" fill="url(#chrome)" stroke="#2a3050" stroke-width="2.5"/>')
    for k in range(-16, 17, 8):
        parts.append(f'<path d="M-6 {k} H{-6 + math.sqrt(max(0, 23 * 23 - k * k)):.1f}" stroke="#4a5578" stroke-width="1.4" opacity="0.75"/>')
        parts.append(f'<path d="M-6 {k} H{-6 - math.sqrt(max(0, 23 * 23 - k * k)):.1f}" stroke="#4a5578" stroke-width="1.4" opacity="0.75"/>')
    parts.append('<circle cx="-6" cy="0" r="23" fill="none" stroke="#f4f6fc" stroke-width="1.5" opacity="0.7"/>')
    parts.append('</g>')

    # --- 피아노 옆 의자 + 빛나는 악보 (드래그 대상) ---
    parts.append('<g transform="translate(800 628)">')
    parts.append('<ellipse cx="0" cy="70" rx="52" ry="9" fill="#04040a" opacity="0.5"/>')
    parts.append('<path d="M-28 14 L-32 70 M28 14 L32 70" stroke="#4a2714" stroke-width="7" stroke-linecap="round"/>')
    parts.append('<rect x="-30" y="-46" width="60" height="10" rx="4" fill="#5a3018"/>')
    parts.append('<path d="M-28 -42 L-26 14 M28 -42 L26 14 M0 -42 V14" stroke="#5a3018" stroke-width="6"/>')
    parts.append('<rect x="-30" y="-6" width="60" height="12" rx="3" fill="#6b3a1e"/>')
    parts.append('</g>')
    parts.append('<g transform="translate(800 606) rotate(-4)">')
    parts.append('<circle cx="0" cy="0" r="62" fill="#ffe9a8" opacity="0.4" filter="url(#glowBig)"/>')
    parts.append('<path d="M-46 -22 Q-20 -30 0 -24 Q20 -30 46 -22 L44 26 Q20 20 0 26 Q-20 20 -44 26 Z" fill="#fff6d8" stroke="#d9b96a" stroke-width="2.5" filter="url(#glow)"/>')
    parts.append('<path d="M0 -24 V26" stroke="#c9a24a" stroke-width="2"/>')
    for side in (-1, 1):
        for st in range(5):
            yy = -14 + st * 8
            parts.append(f'<path d="M{side * 38} {yy} Q{side * 20} {yy - 5} {side * 8} {yy}" fill="none" stroke="#6b5a3a" stroke-width="1.2" opacity="0.75"/>')
        parts.append(f'<ellipse cx="{side * 22}" cy="-2" rx="4.5" ry="3.2" fill="#3a2a18" transform="rotate(-20 {side * 22} -2)"/>')
        parts.append(f'<path d="M{side * 22 + 4} -2 V-14" stroke="#3a2a18" stroke-width="1.4"/>')
    parts.append('</g>')

    # --- 그랜드 피아노 (오른쪽) ---
    parts.append('<ellipse cx="1060" cy="712" rx="190" ry="20" fill="#030308" opacity="0.55"/>')
    # 다리
    parts.append('<path d="M942 626 L950 706 M1196 622 L1200 706" stroke="#0b0914" stroke-width="16" stroke-linecap="round"/>')
    parts.append('<circle cx="950" cy="712" r="10" fill="#c79a45"/><circle cx="1200" cy="712" r="10" fill="#c79a45"/>')
    # 페달 리라
    parts.append('<path d="M1070 630 V700 M1050 700 H1090" stroke="#16121f" stroke-width="8"/>')
    for px in (1050, 1068, 1086):
        parts.append(f'<ellipse cx="{px}" cy="706" rx="8" ry="3.5" fill="#d8a84a"/>')
    # 오픈된 뚜껑(안쪽)
    parts.append('<path d="M930 512 L1008 352 Q1020 336 1042 344 L1225 414 L1228 505 Z" fill="url(#lidInner)" stroke="#090712" stroke-width="4"/>')
    parts.append('<path d="M946 500 L1014 364 L1206 426 L1210 496 Z" fill="none" stroke="#d9a86a" stroke-width="2" opacity="0.45"/>')
    parts.append('<path d="M1104 520 L1128 392" stroke="#1b1526" stroke-width="6" stroke-linecap="round"/>')
    # 본체
    parts.append('<path d="M902 548 Q900 512 946 508 L1152 494 Q1218 492 1228 534 L1236 606 Q1238 644 1198 648 L966 650 Q912 650 902 616 Z" fill="url(#piano)" stroke="#06050c" stroke-width="3"/>')
    parts.append('<path d="M908 546 Q906 514 946 510 L1150 496 Q1214 494 1222 530" fill="none" stroke="#8a7da6" stroke-width="2.5" opacity="0.55"/>')
    # 건반
    parts.append('<polygon points="906,584 990,580 996,628 908,630" fill="#f6eedb" stroke="#2a1a10" stroke-width="2"/>')
    for i in range(7):
        kx = 908 + i * 12
        parts.append(f'<rect x="{kx + 8}" y="586" width="5" height="26" fill="#17121c"/>')
    parts.append('<path d="M908 630 L996 628" stroke="#c9a24a" stroke-width="2" opacity="0.6"/>')
    # 악보대(비어 있음)
    parts.append('<path d="M982 522 L1036 516 L1042 536 L978 542 Z" fill="#2a2036" stroke="#8a7da6" stroke-width="2"/>')
    parts.append('<path d="M985 528 L1033 523" stroke="#b9aed4" stroke-width="1.5" opacity="0.6"/>')

    # --- 바닥 모니터 + 셋리스트 ---
    parts.append('<g transform="translate(122 712)">')
    parts.append('<polygon points="-62,-22 48,-22 68,16 -42,16" fill="#221f30" stroke="#4d4870" stroke-width="2.5"/>')
    parts.append('<polygon points="-52,-14 40,-14 54,8 -36,8" fill="#141220"/>')
    parts.append('<path d="M-42 16 L-46 26 H60 L56 16 Z" fill="#12101c"/>')
    parts.append('</g>')
    parts.append('<g transform="translate(192 694) rotate(9)">')
    parts.append('<ellipse cx="0" cy="26" rx="30" ry="5" fill="#030308" opacity="0.5"/>')
    parts.append('<rect x="-24" y="-30" width="48" height="60" rx="2" fill="#f4ecd6" stroke="#c9b98c" stroke-width="2"/>')
    for i in range(6):
        parts.append(f'<path d="M-17 {-18 + i * 8} Q-2 {-21 + i * 8} {17 if i % 2 == 0 else 7} {-18 + i * 8}" fill="none" stroke="#6b6252" stroke-width="1.6" opacity="0.8"/>')
    parts.append('<circle cx="-17" cy="-20" r="3.5" fill="#e0793c"/>')
    parts.append('</g>')

    # --- 객석 실루엣 + 팬라이트 ---
    parts.append('<rect x="0" y="738" width="1280" height="115" fill="#070512"/>')
    # 관객 머리·어깨
    for _ in range(30):
        hx = rnd.uniform(20, 1260)
        hy = rnd.uniform(806, 850)
        rr = rnd.uniform(16, 24)
        parts.append(f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="{rr:.1f}" ry="{rr * 1.05:.1f}" fill="#0c0920"/>')
        parts.append(f'<rect x="{hx - rr * 1.7:.1f}" y="{hy + rr * 0.6:.1f}" width="{rr * 3.4:.1f}" height="60" rx="{rr:.1f}" fill="#0c0920"/>')
    # 응원봉 손
    for _ in range(22):
        lx = rnd.uniform(40, 1240)
        ly = rnd.uniform(760, 800)
        c = rnd.choice(["#ff7bd5", "#7fe3ff", "#ffd76a", "#c79bff", "#ffa25c"])
        parts.append(f'<path d="M{lx:.1f} {ly + 26:.1f} L{lx + rnd.uniform(-8, 8):.1f} {ly + 46:.1f}" stroke="#1a1430" stroke-width="4"/>')
        parts.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="18" fill="{c}" opacity="0.35" filter="url(#glow)"/>')
        parts.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="6.5" fill="{c}"/>')
        parts.append(f'<circle cx="{lx - 1.5:.1f}" cy="{ly - 1.5:.1f}" r="2.4" fill="#ffffff" opacity="0.8"/>')
    # 별 모양 팬라이트 (아이템)
    parts.append('<g transform="translate(462 782)">')
    parts.append('<circle cx="0" cy="0" r="40" fill="#ffe08a" opacity="0.5" filter="url(#glowBig)"/>')
    parts.append('<path d="M0 30 V64" stroke="#2a2038" stroke-width="6" stroke-linecap="round"/>')
    star = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        rr = 22 if i % 2 == 0 else 9.5
        star.append((math.cos(ang) * rr, math.sin(ang) * rr))
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in star)
    parts.append(f'<polygon points="{pts}" fill="#ffe27a" stroke="#fff6c8" stroke-width="2.5" filter="url(#glow)"/>')
    parts.append('<circle cx="0" cy="0" r="4" fill="#ffffff" opacity="0.9"/>')
    parts.append('</g>')

    # --- 스포트라이트 기구(천장 중앙) ---
    parts.append('<g>')
    parts.append('<rect x="602" y="34" width="76" height="44" rx="8" fill="#141628" stroke="#3c4266" stroke-width="2.5"/>')
    parts.append('<circle cx="624" cy="76" r="11" fill="#fff4c8" filter="url(#glow)"/>')
    parts.append('<circle cx="656" cy="76" r="11" fill="#fff4c8" filter="url(#glow)"/>')
    parts.append('<circle cx="624" cy="76" r="6" fill="#ffffff"/><circle cx="656" cy="76" r="6" fill="#ffffff"/>')
    parts.append('<rect x="632" y="14" width="16" height="24" fill="#252a44"/>')
    parts.append('</g>')

    # --- 꽃가루(색종이) ---
    for _ in range(80):
        cx, cy = rnd.uniform(40, 1240), rnd.uniform(120, 740)
        c = rnd.choice(["#ffd76a", "#ff8ad4", "#7fe3ff", "#ffffff", "#c79bff"])
        rot = rnd.uniform(0, 180)
        parts.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{rnd.choice([3, 4, 5])}" height="{rnd.choice([6, 8, 10])}" rx="1" fill="{c}" opacity="{rnd.uniform(0.35, 0.85):.2f}" transform="rotate({rot:.0f} {cx:.1f} {cy:.1f})"/>')
    # 은은한 별 반짝임
    for _ in range(26):
        sx, sy = rnd.uniform(200, 1100), rnd.uniform(100, 560)
        rr = rnd.uniform(1.5, 3.5)
        parts.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{rr:.1f}" fill="#fff3c4" opacity="{rnd.uniform(0.2, 0.7):.2f}"/>')

    parts.append(grain())
    parts.append('</svg>')
    return "\n".join(parts)


def render(name, svg):
    from playwright.sync_api import sync_playwright

    html_path = pathlib.Path("/tmp") / f"mv_{name}.html"
    png_path = pathlib.Path("/tmp") / f"mv_{name}.png"
    html_path.write_text(
        "<!doctype html><html><head><meta charset='utf-8'><style>"
        "html,body{margin:0;padding:0;background:#000;overflow:hidden}"
        "svg{display:block}"
        "</style></head><body>" + svg + "</body></html>",
        encoding="utf-8",
    )
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto(html_path.as_uri())
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(png_path))
        b.close()
    im = Image.open(png_path).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS)
    out = OUT / name
    im.save(out, "JPEG", quality=92, optimize=True, progressive=True)
    print("saved", out, im.size, out.stat().st_size)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    render("p1.jpg", build_p1())
    render("p2.jpg", build_p2())


if __name__ == "__main__":
    main()
