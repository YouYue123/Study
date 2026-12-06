import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n, a, b = map(int, input().split())
    ans = [ x for x in range(1, n + 1)]
    left, right = 1, n
    if abs(a - b) <= 1 and a + b <= n - 2:
        t, start = min(a, b), 1
        if a < b:
            ans[0], ans[1] = ans[1], ans[0]
            start = 2
        elif a > b:
            ans[-2], ans[-1] = ans[-1], ans[-2]
        for i in range(start, start + 2 * t, 2):
            ans[i], ans[i + 1] = ans[i + 1], ans[i]
    else: 
        ans = []
    if ans:
        print(*ans)
    else:
        print(-1)




def main():
    T = int(input())
    for _ in range(T):
        solve()

main()