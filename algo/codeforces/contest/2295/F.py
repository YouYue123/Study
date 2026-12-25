import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7
def solve():
    n, m, s = map(int, input().split())
    s -= 1
    h = list(map(int, input().split()))
    assert(len(h) == n)
    g = defaultdict(list)
    for _ in range(m):
        u, v = list(map(int, input().split()))
        u -= 1
        v -= 1
        g[u].append(v)
        g[v].append(u)
    for u in range(n):
        if u in g:
            g[u].sort(key=lambda v : h[v])
    dist = [-1] * n
    q = deque()
    q.append(s)
    dist[s] = 0
    ptr = [0] * n
    while q:
        u = q.popleft()
        for v in g[u]:
            if h[u] >= h[v]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
                p = ptr[v]
                limit = 2 * h[u] - h[v]
                while p < len(g[v]) and h[g[v][p]] <= limit:
                    k = g[v][p]
                    if dist[k] == -1:
                        dist[k] = dist[u] + 1
                        q.append(k)
                    p += 1
                ptr[v] = p

    print(*dist)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()