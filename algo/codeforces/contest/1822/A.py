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
    n, t = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    assert(len(a) == n and len(b) == n)
    mx, ans = -INF, -1
    for i in range(n):
        if a[i] <= t and mx <= b[i]:
            mx = b[i]
            ans = i + 1
        t -= 1
    print(ans)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()