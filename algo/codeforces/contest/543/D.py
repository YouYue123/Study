import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD + 10 ** 9 + 3
def solve():
    n = int(input())
    p = list(map(int, input().split()))
    assert(len(p) == n - 1)
    g = [[] for _ in range(n)]
    for i in range(n - 1):
        u, v = i + 1, p[i] - 1
        g[u].append(v)
        g[v].append(u)
    order, parent = [0], [-1] * n
    for u in order:
        for v in g[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)
    down = [1] * n
    for i in range(n - 1, -1, -1):
        u = order[i]
        v = parent[u]
        if v != -1:
            down[v] = down[v] * (down[u] + 1) % MOD
    up = [1] * n
    # for i in range(1, n):
    #     u = order[i]
    #     v = parent[u]
    #     s = 1
    #     for child in g[v]:
    #         if child == u or child == parent[v]:
    #             continue
    #         s = (s * (down[child] + 1)) % MOD
    #     up[u] = (up[v] * s + 1) % MOD
    for v in order:
        children = [u for u in g[v] if u != parent[v]]
        pre = 1
        for u in children:
            up[u] = pre
            pre = (pre * (down[u] + 1)) % MOD
        suf = 1
        for u in reversed(children):
            up[u] = (up[v] * up[u] * suf + 1) % MOD
            suf = (suf * (down[u] + 1)) % MOD
    ans = []
    for u in range(n):
        ans.append(
            up[u] * down[u] % MOD
        )
    print(*ans)
def main():
    solve()

main()