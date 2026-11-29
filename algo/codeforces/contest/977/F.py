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
    a = list(map(int, input().split()))
    assert(n == len(a))
    dp = {}
    pos = {}
    prev = [-1] * n
    k = 0
    end = 0
    for i in range(n):
        num = a[i]
        if num not in dp:
            dp[num] = 1
            pos[num] = i
        minus_one = dp.get(num - 1, 0)
        if minus_one + 1 > dp[num]:
            prev[i] = pos[num - 1]
            dp[num] = minus_one + 1
            pos[num] = i
        if k < dp[num]:
            k = dp[num]
            end = i
    print(k)
    ans = []
    while end != -1:
        ans.append(end + 1)
        end = prev[end]
    ans.reverse()
    print(*ans)

def main():
    solve()

main()