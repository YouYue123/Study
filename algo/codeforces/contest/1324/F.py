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
    a = list(map(int, input().split()))
    assert(len(a) == n)
    g = [[] for _ in range(n)]
    for _ in range(n - 1):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        g[u].append(v)
        g[v].append(u)
    def get_c(x: int) -> int:
        return 1 if a[x] == 1 else -1
    order, parent = [0], [-1] * n
    for u in order:
        for v in g[u]:
            if parent[u] != v:
                parent[v] = u
                order.append(v)
    down = [0] * n
    for u in range(n):
        down[u] = get_c(u)
    for i in range(n - 1, -1, -1):
        u = order[i]
        v = parent[u]
        if v != -1:
            down[v] = down[v] + max(0, down[u])
    up = [-INF] * n
    for i in range(1, n):
        u = order[i]
        v = parent[u]
        up[u] = max(0, up[v]) + down[v] - max(0, down[u])
    ans = []
    for u in range(n):
        ans.append(
            down[u] + max(0, up[u])
        )
    print(*ans)
def main():
    solve()

main()