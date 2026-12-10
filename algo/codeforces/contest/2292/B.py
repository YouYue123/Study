import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n, k, p = map(int, input().split())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    a.sort()
    presum = [0] * (n + 1)
    for i in range(n):
        presum[i + 1] = presum[i] + a[i]
    ans, i = 0, 0
    while i < n:
        if i + k <= n and presum[i + k] - presum[i] <= p:
            ans += p
            i += k
        else:
            ans += presum[n] - presum[i]
            break
    print(ans)

        


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()