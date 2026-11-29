from functools import cache, lru_cache
import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 998244353

def solve():
    n, m = map(int, input().split())
    # m + 2 >= a_0 >= a_1 >= a_2 .... >= a_n
    # prev = q * cur + r
    # a_0
    # n m
    # 3 1
    # 3 3 2
    # 3 2 1
    # 3 2 2
    # n * (m + 2) * m * m
    @cache
    def dfs(i: int, prev: int, cur_sum: int):
        if i == n:
            return 1 if cur_sum == m else 0
        if cur_sum > m:
            return 0
        ans = 0
        for cur in range(1, prev + 1):
            nxt_sum = cur_sum + prev % cur
            if nxt_sum <= m:
                ans += dfs(i + 1, cur, nxt_sum)
        return ans
    ans = 0
    for num in range(m + 2, 0, -1):
        ans += dfs(1, num, 0)
    print(ans % MOD)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()