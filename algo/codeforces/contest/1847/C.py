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
    ans = 0
    xor_set = set()
    cur = 0
    xor_set.add(cur)
    for num in a:
        cur ^= num
        xor_set.add(cur)
    for a in xor_set:
        for b in xor_set:
            ans = max(ans, a ^ b)
    print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()