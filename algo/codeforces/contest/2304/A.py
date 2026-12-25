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
    ans = max(a[0], a[-1]) - 1
    for i in range(1, n - 1):
        ans = max(ans, a[i] - 2)
    print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()