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
    # 000
    # 001
    # 010
    # 011
    # 100
    # 101
    # at least 2 ** k
    k = (n - 1).bit_length() - 1
    # print(k)
    cur = 2 ** k - 1
    # print(cur)
    ans = []
    while cur >= 0:
        ans.append(cur)
        cur -= 1
    cur = 2 ** k
    while cur < n:
        ans.append(cur)
        cur += 1
    print(*ans)
    # tmp = -1
    # for i in range(n - 1):
    #     tmp = max(tmp, ans[i] ^ ans[i + 1])
    # print("cost:",tmp)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()