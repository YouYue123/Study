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
    g, rev_g = [[] for _ in range(n)], [[] for _ in range(n)]
    for i in range(n - 1):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        g[u].append(v)
        rev_g[v].append(u)
    order, parent, cost, total = [0], [-1] * n, [0] * n, 0
    for u in order:
        for v in g[u]:
            if parent[u] != v:
                parent[v] = u
                cost[v] = cost[u]
                order.append(v)
        for v in rev_g[u]:
            if parent[u] != v:
                parent[v] = u
                cost[v] = cost[u] + 1
                total += 1
                order.append(v)
    road_cnt = [0] * n
    road_cnt[0] = total
    for i in range(1, n):
        u = order[i]
        v = parent[u]
        if cost[u] == cost[v]:
            road_cnt[u] = road_cnt[v] + 1
        else:
            road_cnt[u] = road_cnt[v] - 1
    t = min(road_cnt)
    ans = []
    for i in range(n):
        if t == road_cnt[i]:
            ans.append(i + 1)
    print(t)
    print(*ans)



def main():
    solve()

main()