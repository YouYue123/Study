import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n, m = map(int, input().split())
    # 5 = 
    # 1 2 3 4 5
    # 11 12 13 14 15
    # 6 7 8 9 10
    # 16 17 18 19 20
    ans = []
    for i in range(1, n, 2):
        tmp = []
        for j in range(0, m):
            tmp.append(i * m + 1 + j)
        ans.append(tmp)
    for i in range(0, n, 2):
        tmp = []
        for j in range(0, m):
            tmp.append(i * m + 1 + j)
        ans.append(tmp)
    for item in ans:
        print(*item)
    # print("")
def main():
    T = int(input())
    for _ in range(T):
        solve()

main()