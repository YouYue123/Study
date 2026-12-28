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
    a = input().strip()
    i = 0
    ans = 0
    while i < n:
        if i < n - 1 and a[i] == "R" and a[i + 1] == "R":
            ans += 1
            i += 2
        else:
            ans += 1 if a[i] == "B" else 0
            i += 1
    print(ans)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()