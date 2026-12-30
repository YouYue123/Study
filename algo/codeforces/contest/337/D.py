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
    n, m, d = map(int, input().split())
    p = list(map(int, input().split()))
    assert(len(p) == m)
    for i in range(m):
        p[i] -= 1
    g = [[] for _ in range(n)]
    for _ in range(n - 1):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        g[u].append(v)
        g[v].append(u)
    # max dist to p <= d will make it feasible
    order, parent = [0], [-1] * n
    for u in order:
        for v in g[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)
    # print("order", order)
    down_a, down_b, son = [-INF] * n, [-INF] * n, [-1] * n
    for u in p:
        down_a[u] = 0
    # print("before down_a", down_a)
    for i in range(n - 1, -1, -1):
        u = order[i]
        v = parent[u]
        if v != -1:
            c = 1 + down_a[u]
            if c >= down_a[v]:
                down_a[v], down_b[v] = c, down_a[v]
                son[v] = u
            else:
                if c >= down_b[v]:
                    down_b[v] = c
    # print("down_a", down_a)
    # print("down_b", down_b)
    up = [-INF] * n
    # for u in p:
    #     up[u - 1] = 0
    for i in range(1, n):
        u = order[i]
        v = parent[u]
        best = down_a[v] if son[v] != u else down_b[v]
        up[u] = 1 + max(best, up[v])
    # print("up", up)
    ans = 0
    for u in range(n):
        if max(up[u], down_a[u]) <= d:
            # print("possible:", u)
            ans += 1
    print(ans)

        


def main():
    solve()

main()