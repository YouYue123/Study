import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    _ = input()
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    assert(len(a) == len(b))
    max_d = 30
    # c = a ^ b
    # c1 & c2 & c3 & c4
    ans = 0
    def is_ok(mask: int) -> bool:
        return sorted(x & mask for x in a) == sorted(~y & mask for y in b)
    for d in range(max_d, -1, -1):
        cand = ans | (1 << d)
        if is_ok(cand):
            ans = cand
    print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()