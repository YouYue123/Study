import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n = int(input())
    # 0 
    degree = [0] * n
    edges = []
    for _ in range(n - 1):
        u, v = list(map(int, input().split()))
        u -= 1
        v -= 1
        edges.append((u, v))
        degree[u] += 1
        degree[v] += 1

    cur = 0
    ans = [-1] * (n - 1)
    for i in range(n - 1):
        u, v = edges[i]
        if degree[u] == 1 or degree[v] == 1:
            ans[i] = cur
            cur += 1
    for i in range(n - 1):
        if ans[i] == -1:
            ans[i] = cur
            cur += 1
    for item in ans:
        print(item)
    # 1 - 2
    # |
    # 3


def main():
    solve()

main()