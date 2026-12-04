import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    g = [ x.rstrip().lstrip() for x in sys.stdin.readlines() ]
    def is_valid(x: int, s: str) -> bool:
        ok = True
        for i in range(x):
            cur, prev = i, "?"
            while cur < len(s):
                if s[cur] != "?":
                    if prev != "?" and prev != s[cur]:
                        ok = False
                    prev = s[cur]
                if not ok:
                    break
                cur += x
            if not ok:
                break
        return ok
    ans = 0
    for s in g:
        for x in range(1, len(s) + 1):
            if is_valid(x, s):
                ans += x
                break
    print(ans)
    

def main():
    solve()

main()