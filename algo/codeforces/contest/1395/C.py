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
    max_d = 9
    ans = (1 << max_d) - 1
    def ok(mask: int) -> bool:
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
        if ok(ans ^ (1 << d)):
            ans ^= (1 << d) 
    
    print(ans)

def main():
    solve()

main()