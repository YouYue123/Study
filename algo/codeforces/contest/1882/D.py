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
    assert(len(a) == n)
    g = [ [] for _ in range(n)]
    for i in range(n - 1):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        g[u].append(v)
        g[v].append(u)
    order, parent = [0], [-1] * n
    for u in order:
        for v in g[u]:
            if v != parent[u]:
                order.append(v)
                parent[v] = u
    size, total = [1] * n, 0
    for i in range(n - 1, -1, -1):
        u = order[i]
        v = parent[u]
        if v != -1:
            size[v] += size[u]
            total += (a[u] ^ a[v]) * size[u]
    ans = [0] * n
    ans[0] = total
    for i in range(1, n):
        u = order[i]
        v = parent[u]
        c = a[u] ^ a[v]
        ans[u] = ans[v] + (n - size[u]) * c - size[u] * c
    print(*ans)




def main():
    T = int(input())
    for _ in range(T):
        solve()

main()