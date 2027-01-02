import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
from itertools import accumulate
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD + 10 ** 9 + 3
def solve():
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    g = [[] for _ in range(n)]
    for _ in range(m):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        g[u].append(v)
        g[v].append(u)
    # 6 - 1 - 1 - 5 - 1
    dist = [INF] * n
    mx = max(a)
    pq = []
    for u in range(n):
        if a[u] == mx:
            heappush(pq, (0, u))
            dist[u] = 0
    while pq:
        d, u = heappop(pq)
        for v in g[u]:
            nd = max(d + 1, mx - a[v])
            if nd >= dist[v]:     
                continue
            dist[v] = nd
            heappush(pq, (nd, v))
    print(max(dist))
def main():
    T = int(input())
    for _ in range(T):
        solve()

main()