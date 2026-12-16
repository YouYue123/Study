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
    m = [-1,0,1,0,0,1,0,0,1,0,0,1,0,0,1,0]
    ans = 16
    for i in range(n):
        if m[a[i]] == 0:
            ans = min(ans, a[i])
    print(-1) if ans == 16 else print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()