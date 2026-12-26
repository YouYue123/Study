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
    n, m = map(int, input().split())
    g = []
    for _ in range(n):
        g.append(input().strip())
        assert(len(g[-1]) == m)
    def get_brick_cnt(r: str) -> int:
        ans = 0
        for i in range(len(r)):
            if r[i] == "#":
                ans += 1
        return ans
    
    g.sort(key=lambda r : -get_brick_cnt(r))
    # print(g)
    ok = True
    for i in range(n - 1):
        for j in range(m):
            if g[i + 1][j] == "#" and g[i][j] == ".":
                ok = False
                break
    print("YES" if ok else "NO")


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()