import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD
POS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TARGET = 2026

def solve():
    s = [x.strip().split("-") for x in sys.stdin.readlines() if x.strip()]
    g = defaultdict(list)
    for u_str, v_list_str in s:
        u = int(u_str)
        for v_str in v_list_str.split(","):
            v = int(v_str)
            g[u].append(v)
            g[v].append(u)

    def bfs(src: int) -> dict[int, int]:
        d = {src: 0}
        q = deque([src])
        while q:
            v = q.popleft()
            for nxt in g[v]:
                if nxt not in d:
                    d[nxt] = d[v] + 1
                    q.append(nxt)
        return d

    corners = [v for v in g if len(set(g[v])) == 2]
    c1 = corners[0]
    d1 = bfs(c1)
    L = max(d1.values()) // 2

    c2 = next(v for v in corners if d1[v] == L)
    d2 = bfs(c2)

    def grid(v: int) -> tuple[int, int]:
        r = (d1[v] + d2[v] - L) // 2
        c = (d1[v] - d2[v] + L) // 2
        return r, c

    MATS = [(1, 0, 0, 1), (0, -1, 1, 0), (-1, 0, 0, -1), (0, 1, -1, 0),
            (1, 0, 0, -1), (-1, 0, 0, 1), (0, 1, 1, 0), (0, -1, -1, 0)]
    for a, b, c, d in MATS:
        def f(v):
            r, cc = grid(v)
            return a * r + b * cc, c * r + d * cc
        fx, fy = f(1)
        tx, ty = POS[1][0] - fx, POS[1][1] - fy
        if all((f(k)[0] + tx, f(k)[1] + ty) == POS[k] for k in POS):
            x, y = f(TARGET)
            print(f"{x + tx},{y + ty}")

def main():
    solve()

main()