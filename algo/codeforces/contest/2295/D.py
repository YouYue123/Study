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
    s = input().strip()
    cnt, ans, pre = 0, 0, ""
    g = { "L": 0, "R": 0, "U": 1, "D": 1, "": 2}
    for w in s:
        if g[w] == g[pre]:
            if pre != w:
                ans += cnt
            cnt += 1
        else:
            cnt = 1
        pre = w
    print(ans)
         

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()