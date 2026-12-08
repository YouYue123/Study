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
    ans = 0
    for i in range(1, n):
        ans += max(a[i - 1] - a[i], 0)
    print(ans)
def main():
    T = int(input())
    for _ in range(T):
        solve()

main()