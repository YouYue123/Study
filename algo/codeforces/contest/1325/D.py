import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    u, v = map(int, input().split())
    # xor -> u
    # sum -> v
    # 2 3
    # 11
    # x + y
    if v < u or (v - u) % 2 == 1:
        print(-1)
        return
    ans = []
    if u == v:
        if u != 0:
            ans = [u]
    else:
        d = (v - u) // 2
        if u + d == u ^ d:
            ans = [u + d, d]
        else:
            ans = [u, d, d]
    print(len(ans))
    if ans:
        print(*ans)
def main():
    solve()

main()