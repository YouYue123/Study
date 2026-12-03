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
    # 5 1 4 3 6 2
    # for i in range(1, n):
    #     if a[i] < a[0]:
    ans = a[0] < a[n - 1]
    print("YES") if ans else print("NO")


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()