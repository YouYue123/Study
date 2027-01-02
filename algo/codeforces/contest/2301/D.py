import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
from itertools import accumulate
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = 10 ** 18
def solve():
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    a.sort(reverse=True)
    b.sort(reverse=True)
    assert(len(a) == n and len(b) == m)
    p_a, p_b = list(accumulate(a)), list(accumulate(b))
    ans = -INF
    for i in range(n):
        for j in (i - 1, i, i + 1):
            if j < 0 or j >= m:
                continue
            last = 0
            if i > j:
                last = a[i]
            elif i < j:
                last = b[j]
            else:
                last = min(a[i], b[j])
            ans = max(ans, 2 * (p_a[i] + p_b[j]) - last)
    print(ans)



def main():
    T = int(input())
    for _ in range(T):
        solve()

main()