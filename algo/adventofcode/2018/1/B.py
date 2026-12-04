import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    g = [ x.rstrip() for x in sys.stdin.readlines() ]
    ans = 0
    cnt = defaultdict(int)
    found = False
    while True:
        for r in g:
            sign = 1
            if r[0] == "-":
                sign = -1
            ans += sign * int(r[1:])
            cnt[ans] += 1
            if cnt[ans] == 2:
                found = True
                break
        if found:
            break
    print(ans)
def main():
    solve()

main()