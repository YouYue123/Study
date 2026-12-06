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
    # m * (m + 1) / 2 + r = k
    ans = []
    cur = 1
    while cur * (cur + 1) // 2 <= k:
        ans.append(2)
        cur += 1
    cur -= 1
    r = k - cur * (cur + 1) // 2
    if r > 0:
        ans.append(-(2 * (cur - r) + 1))
    while len(ans) < n:
        ans.append(-1000)
    print(*ans)
    



def main():
    T = int(input())
    for _ in range(T):
        solve()

main()