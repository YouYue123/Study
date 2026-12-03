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
    ans = []
    k = (n - 1).bit_length() - 1
    cur = 2 ** k - 1
    while cur >= 0:
        ans.append(cur)
        cur -= 1
    cur = 2 ** k
    while cur < n:
        ans.append(cur)
        cur += 1
    print(*ans)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()