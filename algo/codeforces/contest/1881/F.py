import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD
def solve():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    assert(len(a) == k)
    g = [ [] for _ in range(n)]
    for _ in range(n - 1):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        g[u].append(v)
        g[v].append(u)
    order, parent = [0], [-1] * n
    for u in order:
        for v in g[u]:
            if parent[u] != v:
                parent[v] = u
                order.append(v)
    first, second , son = [-INF] * n, [-INF] * n, [-1] * n
    for u in a:
        first[u - 1] = 0
    for i in range(n - 1, -1, -1):
        u = order[i]
        v = parent[u]
        if v != -1:
            c = first[u] + 1
            if c > first[v]:
                first[v], second[v] = c, first[v]
                son[v] = u
            elif c == first[v]:
                first[v], second[v] = c, c
                son[v] = u
            else:
                if c > second[v]:
                    second[v] = c
    up = [-INF] * n
    for i in range(1, n):
        u = order[i]
        v = parent[u]
        best = second[v] if son[v] == u else first[v]
        up[u] = 1 + max(up[v], best)
    
    ans = INF
    for u in range(n):
        ans = min(ans, max(up[u], first[u]))
    print(ans)
def main():
    T = int(input())
    for _ in range(T):
        solve()

main()