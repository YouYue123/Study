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
    max_d = 32
    mask = (1 << max_d) - 1
    def is_ok(mask: int) -> bool:
        for x in a:
            ok = False
            for y in b:
                if (x & y) | mask == mask:
                    ok = True
                    break
            if not ok:
                return False
        return True
    for d in range(max_d - 1, -1, -1):
        if is_ok(mask ^ (1 << d)):
            mask ^= (1 << d)
    print(mask)

def main():
    solve()

main()