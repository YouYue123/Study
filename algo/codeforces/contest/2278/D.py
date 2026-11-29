import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
INF = 10 ** 18
input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n = int(input())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    min_op = max(a) - min(a)
    a.sort()
    min_cost = 0
    for i in range(1, n):
        min_cost += (a[i] - a[i - 1]) * min(i, n - i)
    print(min_cost, min_op)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()