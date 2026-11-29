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
    b = []
    for i in range(n):
        b.append(pow(-1, i) * a[i])
    b.sort()
    ans = 0
    for i in range(n // 2):
        ans -= b[i]
    for i in range(n // 2, n):
        ans += b[i]
    print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()