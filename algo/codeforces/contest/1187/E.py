import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n = int(input())
    g = [[] for _ in range(n)]
    for i in range(n - 1):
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
    # print("order", order)
    size, total = [1] * n, 0
    for i in range(n - 1, -1, -1):
        u = order[i]
        v = parent[u]
        if v != -1:
            size[v] += size[u]
        total += size[u]
    points = [0] * n
    points[0] = total
    ans = total
    # print("size", size)
    # print("total", total)
    for i in range(1, n):
        u = order[i]
        v = parent[u]
        # print(v)
        points[u] = points[v] + (n - size[u]) - size[u]
        ans = max(ans, points[u])
    print(ans)


def main():
    solve()

main()