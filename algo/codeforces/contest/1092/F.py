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
    a = list(map(int, input().split()))
    s = sum(a)
    assert(len(a) == n)
    g = [ [] for _ in range(n)]
    for i in range(n - 1):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        g[u].append(v)
        g[v].append(u)
    order, depth, parent = [0], [0] * n, [-1] * n
    for u in order:
        for v in g[u]:
            if v != parent[u]:
                parent[v] = u
                depth[v] = depth[u] + 1
                order.append(v)
    total, size, dist = 0, [ a[i] for i in range(n)], [0] * n
    for i in range(n - 1, -1, -1):
        u = order[i]
        v = parent[u]
        total += depth[u] * a[u]
        if v != -1:
            size[v] += size[u]
    # 7 + 10 + 4 + 1 * 2 +  6 * 2 + 5 * 2 +  1 * 2
    # print("total", total)
    # print("size", size)
    dist[order[0]] = total 
    ans = total
    for i in range(1, n):
        u = order[i]
        v = parent[u]
        dist[u] = dist[v] + s - 2 * size[u]
        ans = max(ans, dist[u])
    print(ans)

def main():
    solve()

main()