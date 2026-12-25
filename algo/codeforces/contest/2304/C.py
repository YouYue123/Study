import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n, s = map(int, input().split())
    ans = []
    if (1 + n) * n // 2 > s:
        print(-1)
        return
    # (2 * x + n - 1) * n // 2 <= s
    # xn + (n - 1) * n // 2 <= s
    # x = (s  - (n - 1) * n // 2) // n
    x = (s - (n - 1) * n // 2) // n
    for i in range(x, x + n):
        ans.append(i)
    gap = s - sum(ans)
    # print("sum", sum(ans), "gap", gap)
    for i in range(len(ans) - gap, len(ans)):
        ans[i] += 1
    print(*ans)
    

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()