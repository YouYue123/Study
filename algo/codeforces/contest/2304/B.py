import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    s = input().strip()
    n = len(s)
    if s[-1] == "L":
        print(-1)
        return
    ans = 1
    for i in range(n - 1, -1, -1):
        if s[i] == "S":
            ans = ans * 2 + 1
        else:
            ans += 1
    print(ans)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()