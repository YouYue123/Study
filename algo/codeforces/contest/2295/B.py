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
    pos = [-1] * (n + 1)
    for i in range(n):
        pos[a[i]] = i
    cur, ans = 0, 0
    for i in range(n, 0, -1):
        ans += abs(pos[i] - cur)
        cur = pos[i]
    print(ans)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()