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
    assert(n == len(a))
    X = 10 ** 6 - max(a)
    ans = []
    ans.append(f"1 {n} {X}")
    for i in range(n):
        ans.append(f"2 {i + 1} {a[i] + X - i}")
    print(len(ans))
    for item in ans:
        print(item)
    # def apply():
    #     for row in ans:
    #         t, i, k = [ int(x) for x in row.split(" ") ]
    #         if t == 1:
    #             for j in range(i):
    #                 a[j] += k
    #         elif t == 2:
    #             for j in range(i):
    #                 a[j] %= k
    # apply()
    # print(a)
def main():
    solve()

main()