import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD
def solve():
    n = int(input())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    # 6
    # 3 5 2 2 8 1
    # 3 5 2 ｜ 2 8 ｜1
    cur_len, mn = 0, INF
    ans = 0
    for i in range(n):
        cur_len += 1
        mn = min(mn, a[i])
        if cur_len >= mn:
            ans += 1
            mn = INF
            cur_len = 0
    print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()