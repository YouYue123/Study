import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    l, r  = map(int, input().split())
    ans = max(abs(l), abs(r)) - min(abs(l), abs(r))
    if l <= 0 and r >= 0:
        ans = max(0, ans - 1)
    print(ans)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()