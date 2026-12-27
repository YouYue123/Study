import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right

input = sys.stdin.readline
MOD = 10 ** 9 + 7
MAX = 2 ** 30 - 1
def solve():
    n = int(input())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    pq, ans = [ (x, 1) for x in a] , 0
    heapify(pq)
    while pq:
        x, freq = heappop(pq)
        while pq and pq[0][0] == x:
            freq += heappop(pq)[1]
        if x > MAX:
            ans += freq * (freq - 1) // 2
            break
        ans += freq - 1
        if freq > 1:
            heappush(pq, (x + (x & (-x)), freq - 1))
    print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()