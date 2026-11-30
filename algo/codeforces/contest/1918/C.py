import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    a, b, r = map(int, input().split())
    def best_free(a: int, b: int, n: int):
        for d in range(n - 1, -1, -1):
            if a & (1 << d) == b & (1 << d):
                a |= (1 << d)
                b |= (1 << d)
            else:
                if a < b:
                    a |= (1 << d)
                    b &= ~(1 << d)
                else:
                    b |= (1 << d)
                    a &= ~(1 << d)
        return abs(a - b)

    best = abs((a ^ r) - (b ^r))
    for d in range(r.bit_length()):
        if r >> d & 1:
            hi = (r >> (d + 1)) << (d + 1)
            best = min(best, best_free(a ^ hi, b ^ hi, d))
    print(best)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()