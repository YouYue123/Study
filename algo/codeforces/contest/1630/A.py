import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n, k = map(int, input().split())
    # k = 0, every pair and is 0
    # 00 
    # 01
    # 10
    # 11
    # 0 7
    # 1 5
    # 2 3
    # 4 6
    ans = []
    if k != n - 1:
        for i in range(n // 2):
            ans.append([i, n - 1 - i])
        if k >= n // 2:
            ans[n - k - 1][0], ans[0][1] = ans[0][1], ans[n - k - 1][0]
        else:
            ans[k][1], ans[0][1] = ans[0][1], ans[k][1]
    elif n != 4:
        ans = [[n - 1, n - 2], [1, n - 3], [0, 2]]
        for i in range(3, n // 2):
            ans.append([i, n - 1 - i])
    def get_sum():
        tmp = 0
        for a, b in ans:
            tmp += a & b
        return tmp
    if ans:
        for a, b in ans:
            print(a, b)
        assert(get_sum() == k)
    else:
        print(-1)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()