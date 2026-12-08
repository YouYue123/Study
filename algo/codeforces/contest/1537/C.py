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
    a.sort()
    cur_diff = MOD
    left, right = -1, -1
    for i in range(n - 1):
        if a[i + 1] - a[i] <= cur_diff:
            cur_diff = a[i + 1] - a[i]
            left, right = i, i + 1
    ans = []
    for i in range(right, n):
        ans.append(a[i])
    for i in range(left + 1):
        ans.append(a[i])
    if len(ans) == 2:
        ans = reversed(ans)
    print(*ans)
    


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()