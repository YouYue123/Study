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
    assert(len(a) == n)
    # a * a + b * b --> a' * a' + b' * b'
    # a' = a & b, b' = a | b
    # b' >= b, a' <= a
    # 1, 3, 5
    # 001
    # 011
    # 101
    cnt = [0] * 21
    for num in a:
        for d in range(21):
            if num & (1 << d):
                cnt[d] += 1
    ans = 0
    for _ in range(n):
        cur = 0
        for d in range(21):
            if cnt[d] > 0:
                cnt[d] -= 1
                cur += (1 << d)
        ans += cur * cur
    print(ans)

def main():
    solve()

main()