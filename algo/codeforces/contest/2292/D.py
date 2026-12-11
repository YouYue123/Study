import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from functools import cache, lru_cache
input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input(    ).split()))
    assert(len(a) == n)
    assert(len(b) == n)
    # @cache
    # def dfs(i: int, turn: int) -> int:
    #     if i == n:
    #         return 0
    #     d = a[i] - b[i]
    #     ans = 0
    #     if turn == 0: # Sunny on left
    #         ans = max(d + dfs(i + 1, 0), dfs(i + 1, 1))
    #     elif turn == 1: # Aubrey on left
    #         ans = min(-d + dfs(i + 1, 1), dfs(i + 1, 0))
    #     return ans
    # ans = dfs(0, 0)
    dp = [ [0] * 2 for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        d = a[i] - b[i]
        dp[i][0] = max(d + dp[i + 1][0], dp[i + 1][1])
        dp[i][1] = min(-d + dp[i + 1][1], dp[i + 1][0])
    # print(dp)
    ans = dp[0][0]
    if ans > 0:
        print("Sunny")
    elif ans == 0:
        print("Draw")
    else:
        print("Aubrey")



def main():
    T = int(input())
    for _ in range(T):
        solve()

main()