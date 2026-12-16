#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2016-03-13 구글 딥마인드 챌린지 매치 제4국 — 알파고(흑) vs 이세돌(백) 공식 기보.

기보 출처(두 곳 대조, 수순 완전 일치):
  1) Andries Brouwer 의 기보 모음  https://homepages.cwi.nl/~aeb/go/games/games/AlphaGo/LeeSedol/4.sgf
  2) gokifu.com  http://gokifu.com/s/2iq8-gokifu-20160313-Alphago%28%29-Lee_Sedol%289p%29.html
     (PB[Alphago] PW[Lee Sedol] DT[2016-03-13] RE[W+R] KM[7.5] RU[Chinese])

수순 문자열은 위 1)의 SGF 에서 ;B[..];W[..] 만 그대로 옮긴 것이다.
"""
import re

SGF_MOVES = """
;B[pd];W[dp];B[cd];W[qp];B[op];W[oq];B[nq];W[pq];B[cn];W[fq]
;B[mp];W[po];B[iq];W[ec];B[hd];W[cg];B[ed];W[cj];B[dc];W[bp]
;B[nc];W[qi];B[ep];W[eo];B[dk];W[fp];B[ck];W[dj];B[ej];W[ei]
;B[fi];W[eh];B[fh];W[bj];B[fk];W[fg];B[gg];W[ff];B[gf];W[mc]
;B[md];W[lc];B[nb];W[id];B[hc];W[jg];B[pj];W[pi];B[oj];W[oi]
;B[ni];W[nh];B[mh];W[ng];B[mg];W[mi];B[nj];W[mf];B[li];W[ne]
;B[nd];W[mj];B[lf];W[mk];B[me];W[nf];B[lh];W[qj];B[kk];W[ik]
;B[ji];W[gh];B[hj];W[ge];B[he];W[fd];B[fc];W[ki];B[jj];W[lj]
;B[kh];W[jh];B[ml];W[nk];B[ol];W[ok];B[pk];W[pl];B[qk];W[nl]
;B[kj];W[ii];B[rk];W[om];B[pg];W[ql];B[cp];W[co];B[oe];W[rl]
;B[sk];W[rj];B[hg];W[ij];B[km];W[gi];B[fj];W[jl];B[kl];W[gl]
;B[fl];W[gm];B[ch];W[ee];B[eb];W[bg];B[dg];W[eg];B[en];W[fo]
;B[df];W[dh];B[im];W[hk];B[bn];W[if];B[gd];W[fe];B[hf];W[ih]
;B[bh];W[ci];B[ho];W[go];B[or];W[rg];B[dn];W[cq];B[pr];W[qr]
;B[rf];W[qg];B[qf];W[jc];B[gr];W[sf];B[se];W[sg];B[rd];W[bl]
;B[bk];W[ak];B[cl];W[hn];B[in];W[hp];B[fr];W[er];B[es];W[ds]
;B[ah];W[ai];B[kd];W[ie];B[kc];W[kb];B[gk];W[ib];B[qh];W[rh]
;B[qs];W[rs];B[oh];W[sl];B[of];W[sj];B[ni];W[nj];B[oo];W[jp]
"""
# ↑ 180수. 마지막 ;B[oo];W[jp] 뒤에 알파고가 돌을 던졌습니다(180수, W+R).

_MOVE_RE = re.compile(r";([BW])\[([a-s])([a-s])\]")

# SGF 좌표는 왼쪽 윗변이 기준이다(aa = 좌상단). 그래서 행은 위에서 센 값을 뒤집어
# "아래에서 센 index" 로 바꿔 둔다 — 그래야 바둑 좌표(1~19, 맨 아래가 1)와 맞는다.
# (색, 열 index 0..18 (a=0 = 왼쪽), 행 index 0..18 (0 = 맨 아래))
MOVES = [
    (m.group(1), ord(m.group(2)) - 97, 18 - (ord(m.group(3)) - 97))
    for m in _MOVE_RE.finditer(SGF_MOVES)
]

EMPTY, BLACK, WHITE = 0, 1, 2


class GoBoard:
    """19×19 바둑판 — 착수·따냄(사석 제거)·자충수 금지·패 금지."""

    def __init__(self, size=19):
        self.size = size
        self.b = [[EMPTY] * size for _ in range(size)]  # b[row][col], row 0 = 맨 아래
        self.captured = {BLACK: 0, WHITE: 0}  # 잡힌 돌 수(색별)
        self.ko = None  # 단패 직후 다시 둘 수 없는 자리 (row, col)

    def get(self, c, r):
        return self.b[r][c]

    def _group(self, c, r):
        """(돌 색, 같은 색 연결 돌 목록, 활로 집합)"""
        color = self.b[r][c]
        stones, libs, stack = [(c, r)], set(), [(c, r)]
        seen = {(c, r)}
        while stack:
            x, y = stack.pop()
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if not (0 <= nx < self.size and 0 <= ny < self.size):
                    continue
                v = self.b[ny][nx]
                if v == EMPTY:
                    libs.add((nx, ny))
                elif v == color and (nx, ny) not in seen:
                    seen.add((nx, ny))
                    stones.append((nx, ny))
                    stack.append((nx, ny))
        return color, stones, libs

    def play(self, color, c, r):
        """착수. 잡힌 돌은 self.captured 에 더하고, 자충수·패면 False."""
        if not (0 <= c < self.size and 0 <= r < self.size):
            return False
        if self.b[r][c] != EMPTY:
            return False
        if self.ko == (c, r):
            return False
        self.b[r][c] = color
        other = WHITE if color == BLACK else BLACK
        removed = 0
        for nc, nr in ((c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)):
            if 0 <= nc < self.size and 0 <= nr < self.size and self.b[nr][nc] == other:
                _, stones, libs = self._group(nc, nr)
                if not libs:
                    for sc, sr in stones:
                        self.b[sr][sc] = EMPTY
                    removed += len(stones)
        self.captured[other] += removed
        # 자충수(자기 활로가 없어지는 수) — 따낸 돌이 있으면 살아남는다.
        _, _, my_libs = self._group(c, r)
        if not my_libs:
            self.b[r][c] = EMPTY
            return False
        # 단패: 한 점만 따낸 경우 그 자리를 다음 상대에게 금지
        if removed == 1:
            _, my_stones, my_libs = self._group(c, r)
            if len(my_stones) == 1 and len(my_libs) == 1:
                self.ko = next(iter(my_libs))
            else:
                self.ko = None
        else:
            self.ko = None
        return True


def simulate(nmoves):
    """1수부터 nmoves 수까지 두고 (바둑판, 마지막 수 색) 돌려준다."""
    g = GoBoard()
    last = None
    for i, (color, c, r) in enumerate(MOVES[:nmoves], 1):
        col = BLACK if color == "B" else WHITE
        if not g.play(col, c, r):
            raise RuntimeError("%d수 %s[%s%s] 가 둘 수 없는 자리입니다" % (i, color, chr(97 + c), chr(97 + r)))
        last = (i, col, c, r)
    return g, last


def point_name(c, r):
    """좌표를 사람이 읽는 이름으로 — 예: (10, 8) -> K10 (바둑 좌표: 가로 A~T, 세로 1~19)."""
    letters = "ABCDEFGHJKLMNOPQRST"  # I 를 건너뛴다
    return "%s%d" % (letters[c], r + 1)


def percent_of(c, r, grid_x0, grid_y0, cell, width=1280, height=853):
    """(col,row) 교차점 중심의 그림 안 백분율 좌표. row 는 맨 아래가 0 이라 위에서 뒤집는다."""
    px = grid_x0 + c * cell
    py = grid_y0 + (18 - r) * cell
    return px, py, px / width * 100.0, py / height * 100.0


if __name__ == "__main__":
    g, last = simulate(77)
    print("총 수 %d개 (기보 180수)" % len(MOVES))
    print("1~77수 진행 후 마지막 수:", last)
    print("잡힌 돌 — 흑 %d, 백 %d" % (g.captured[BLACK], g.captured[WHITE]))
    print()
    print("   " + " ".join(chr(97 + i) for i in range(19)))
    for r in range(18, -1, -1):
        row = ["X" if g.get(c, r) == BLACK else "O" if g.get(c, r) == WHITE else "." for c in range(19)]
        print("%2d %s" % (r + 1, " ".join(row)))
    print()
    c, r = 10, 8  # k9
    print("78수 자리 k9 = %s : 지금 %r, 위 %s, 아래 %s, 왼쪽 %s, 오른쪽 %s" % (
        point_name(c, r), g.get(c, r),
        g.get(c, r + 1), g.get(c, r - 1), g.get(c - 1, r), g.get(c + 1, r)))
