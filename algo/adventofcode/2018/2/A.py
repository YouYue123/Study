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
    a, b = 0, 0
    for w in g:
        cnt = Counter(w)
        has_a, has_b = False, False
        for key in cnt:
            if cnt[key] == 2:
                has_a = True
            if cnt[key] == 3:
                has_b = True
        a += has_a
        b += has_b
    print(a * b)
            
def main():
    solve()

main()