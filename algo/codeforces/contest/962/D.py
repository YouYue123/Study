import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n = int(input())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    # 3 4 1 2 2 1 1
    # 3 4 1 4 1 1
    # 3 8 1 1 1
    # 3 8 2 1
    pos = defaultdict(int)
    for i in range(n):
        t = a[i]
        while t in pos:
            pre = pos[t]
            pos.pop(t)
            t *= 2
        pos[t] = i
    # print(pos)
    tmp = [-1] * n
    for key in pos.keys():
        tmp[pos[key]] = key
    ans = []
    for i in range(n):
        if tmp[i] != -1:
            ans.append(tmp[i])
    print(len(ans))
    print(*ans)
        



def main():
    solve()

main()