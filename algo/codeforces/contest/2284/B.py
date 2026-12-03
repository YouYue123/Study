import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    assert(n == len(a))
    a.sort()
    mx_a = max(a)
    cnt = Counter(a)
    ans = []
    # -10 0 0 10
    if cnt[mx_a] <= k:
        p1 = reversed(a[:n - k])
        p2 = a[n - k:]
        # print(len(p1), len(p2))
        ans += p2
        ans += p1
    if ans:
        print("YES")
        print(*ans)
    else:
        print("NO")



def main():
    T = int(input())
    for _ in range(T):
        solve()

main()