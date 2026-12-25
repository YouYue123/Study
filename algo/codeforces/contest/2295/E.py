import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from functools import cache

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n = int(input())
    cnt = defaultdict(int)
    mx_x, mx_y = 0, 0
    # 1 1
    # 1 3
    # 3 2
    # 3 1
    # 1 3
    # 3 3
    # 2 1
    # 2 3
    # 2 3
    for _ in range(n):
        x, y = [int(x) for x in input().split()]
        cnt[(x, y)] += 1
        mx_x, mx_y = max(mx_x, x), max(mx_y, y)
    dp = [ [0] * (mx_y + 1) for _ in range(mx_x + 1)]
    # @cache
    # def dfs(i: int, j: int) -> int:
    #     if i > mx_x or j > mx_y:
    #         return 0
    #     return cnt[(i, j)] + max(dfs(i, j + 1), dfs(i + 1, j))
    # print(dfs(0, 0))
    for x in range(mx_x + 1):
        for y in range(mx_y + 1):
            dp[x][y] = cnt[(x, y)] + max(dp[x][y - 1], dp[x - 1][y])
    
    print(dp[mx_x][mx_y])


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()