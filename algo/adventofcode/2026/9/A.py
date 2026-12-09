import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

U, D, L, R = 1, 2, 4, 8
DIRS = [
    (U, -1, 0, D), 
    (D, 1, 0, U), 
    (L, 0, -1, R), 
    (R, 0, 1, L)
] 
SHAPE = {
    "|": U | D, 
    "-": L | R, 
    "F": D | R, 
    "7": D | L, 
    "L": U | R, 
    "J": U | L
}
COST = { "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13 }


def solve():
    g = [x.strip() for x in sys.stdin.read().split("\n") if x.strip()]
    m, n = len(g), len(g[0])

    cand = [[None] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            c = g[i][j]
            if c == ".":
                cand[i][j] = set(SHAPE)
            elif c != "#":
                cand[i][j] = {c}

    def ok(i, j, c):
        for d, di, dj, od in DIRS:
            want = bool(SHAPE[c] & d)             
            x, y = i + di, j + dj
            if not (0 <= x < m and 0 <= y < n) or cand[x][y] is None:
                if want:                   
                    return False
                continue
            if not any(bool(SHAPE[e] & od) == want for e in cand[x][y]):
                return False
        return True

    changed = True
    while changed:
        changed = False
        for i in range(m):
            for j in range(n):
                cs = cand[i][j]
                if cs is None or len(cs) == 1:
                    continue
                keep = {c for c in cs if ok(i, j, c)}
                if keep != cs:
                    cand[i][j] = keep
                    changed = True

    ans = 0
    for i in range(m):
        for j in range(n):
            cs = cand[i][j]
            if cs is not None and len(cs) == 1:
                c = next(iter(cs))
                ans += COST[c] * (1 + i + 1000 * j)
    print(ans)


solve()