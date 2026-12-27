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
    in_degree = [0] * n
    g = defaultdict(list)
    for i in range(n - 1):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        if a[u] < a[v]:
            g[u].append(v)
            in_degree[v] += 1
        elif a[u] > a[v]:
            g[v].append(u)
            in_degree[u] += 1
        else:
            g[u].append(v)
            g[v].append(u)
            in_degree[u] += 1
            in_degree[v] += 1
    q = deque()
    for u in range(n):
        if in_degree[u] == 0 and len(g[u]) == 1:
            q.append(u)
    cnt, order, diff = 0, [], [0] * n
    # f[v] = f[u] + 1
    while q:
        u = q.popleft()
        order.append(u)
        cnt += 1
        for v in g[u]:
            in_degree[v] -= 1
            if in_degree[v] == 0 and len(g[v]) == 1:
                q.append(v)
    for u in reversed(order):
        v = g[u][0]
        diff[u] = diff[v] + 1
    base = max(1, n - cnt)
    ans = [0] * n
    for i in range(n):
        ans[i] = diff[i] + base
    print(*ans)
    # print(max(1, n - cnt))

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()