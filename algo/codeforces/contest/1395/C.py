import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7
MAX_D = 18
def solve():
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    assert(len(a) == n)
    assert(len(b) == m)
    def ok (mask: int):
        return all(
            any((x & y) | mask == mask for y in b) 
            for x in a
        )
    mask = (1 << 9) - 1
    for b in range(8, -1, -1):
        if ok(mask ^ (1 << b)):
            mask ^= 1 << b
    print(mask)


def main():
    solve()

main()