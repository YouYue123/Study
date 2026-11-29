from operator import xor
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
    # 0 2 5 1
    # 000
    # 010
    # 101
    # 001
    # 1 2 3
    # 001
    # 010
    # 011
    # 8 2 4 12 1
    # 1000
    # 0010
    # 0100
    # 1100
    # 0001
    # 0 1 3
    # 000
    # 001
    # 011
    # a_m+1 = a_i ^ a_i+1 ^...^a_m
    ans = 0
    cur = 0
    xor_set = set()
    xor_set.add(0)
    for i in range(n):
        cur = cur ^ a[i]
        xor_set.add(cur)
    for pos_1 in xor_set:
        for pos_2 in xor_set:
            ans = max(ans, pos_1 ^ pos_2)
    print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()