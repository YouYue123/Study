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
    # 6
    # 5 2 7 3 1 4
    # 1 2
    # 1 3
    # 1 4
    # 4 5
    # 4 6
    # 1 <- 2
    #   -> 3
    #   <- 4 <- 5
    #.       -> 6
    q = deque()
    for u in range(n):
        if in_degree[u] == 0 and len(g[u]) == 1:
            q.append(u)
    # print("q:", q)
    # print("in_degree", in_degree)
    # print("g:", g)
    cnt = 0
    while q:
        u = q.popleft()
        cnt += 1
        for v in g[u]:
            in_degree[v] -= 1
            if in_degree[v] == 0 and len(g[v]) == 1:
                q.append(v)
    print(max(1, n - cnt))

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()