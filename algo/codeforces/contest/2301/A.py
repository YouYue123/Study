import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD + 10 ** 9 + 3
def solve():
    n = int(input())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    d = set(a)
    ans = 0
    for i in range(n):
        for j in range(n):
            cur = a[i] + a[j]
            if cur in d:
                d.remove(cur)
                ans += 1
    print(ans)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()