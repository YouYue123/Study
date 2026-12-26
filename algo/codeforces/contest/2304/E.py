import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from functools import lru_cache
input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n = int(input())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    base = 0
    for i in range(n - 1):
        base += abs(a[i + 1] - a[i])
    
    # @lru_cache
    # def dfs(i: int, swapped: bool):
    #     if i >= n - 1:
    #         return 0
    #     ans = dfs(i + 1, False)
    #     pre = a[i - 2] if swapped else a[i - 1]
    #     before, after = 0, 0
    #     if i > 0:
    #         before += abs(a[i] - pre)
    #         after += abs(a[i + 1] - pre)
    #     if i + 2 < n:
    #         before += abs(a[i + 2] - a[i + 1])
    #         after += abs(a[i + 2] - a[i])
    #     gain = after - before
    #     ans = min(ans, gain + dfs(i + 2, True))
    #     return ans
    dp = [[0, 0] for _ in range(n + 1)]
    for i in range(n - 2, -1, -1):
        ans_no_swap = dp[i + 1][0]
        for swapped in (0, 1):
            pre = a[i - 2] if swapped else a[i - 1]
            before, after = 0, 0
            if i > 0:
                before += abs(a[i] - pre)
                after += abs(a[i + 1] - pre)
            if i + 2 < n:
                before += abs(a[i + 2] - a[i + 1])
                after += abs(a[i + 2] - a[i])
            gain = after - before
            dp[i][swapped] = min(ans_no_swap, gain + dp[i + 2][1])
        
    print(base + dp[0][0])

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()