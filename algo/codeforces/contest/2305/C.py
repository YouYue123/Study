import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD
def solve():
    n = int(input())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    ok, ans = True, 0
    for i in range(n - 1):
        if abs(a[i + 1] - a[i]) > 1:
            ok = False
            break
    for i in range(n):
        pre = INF if i == 0 else a[i - 1]
        pos = INF if i == n - 1 else a[i + 1]
        if a[i] <= min(pre, pos):
            ans += 1
    print(ans if ok else -1)



def main():
    T = int(input())
    for _ in range(T):
        solve()

main()