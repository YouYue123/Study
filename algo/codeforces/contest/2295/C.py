import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD
def solve():
    n, x = map(int, input().split())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    pre, ok, ans = a[0], True, ["-"]
    for i in range(1, n):
        cand = [(a[i], "-"), (a[i] + x, "+"), (a[i] * x, "*")]
        cand.sort(key=lambda x : x[0])
        find = False
        for num, symbol in cand:
            if num >= pre:
                ans.append(symbol)
                pre = num
                find = True
                break
        if not find:
            ok = False
            break
    print("".join(ans)) if ok else print(-1)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()