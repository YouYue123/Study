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
    t = list(map(int, input().split()))
    items = sorted(zip(a, t))
    pq = []
    i, ans, pos, total = 0, 0, 0, 0
    while i < n or pq:
        if not pq:
            pos = items[i][0]
        while i < n and items[i][0] <= pos:
            total += items[i][1]
            heappush(pq, (-items[i][1]))
            i += 1
        total += heappop(pq)
        ans += total
        pos += 1

    print(ans)

def main():
    solve()

main()