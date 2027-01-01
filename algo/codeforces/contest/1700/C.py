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
    diff = [0] * n
    diff[0] = a[0]
    for i in range(1, n):
        diff[i] = a[i] - a[i - 1]
    # print("diff:", diff)
    # target diff arr zero + level to 0
    # action 1 -> diff[i + 1] += 1
    # action 2 -> diff[i] -= 1
    # action 3 -> all level up 1
    first, ans = a[0], 0
    for i in range(n - 1, 0, -1):
        if diff[i] >= 0:
            ans += diff[i]
        else:
            ans += -diff[i]
            a[0] += diff[i]
    ans += abs(a[0])
    print(ans)
def main():
    T = int(input())
    for _ in range(T):
        solve()

main()