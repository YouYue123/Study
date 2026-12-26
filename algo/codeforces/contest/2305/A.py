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
    a, d, l, r, k = map(int, input().split())
    cnt, ans = 0, 0
    while cnt < k:
        if cnt == 0:
            ans = a
        else:
            ans += d
        if ans >= l and ans <= r:
            ans = r + 1
        cnt += 1
    print(ans)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()