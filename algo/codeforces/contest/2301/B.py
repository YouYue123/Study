import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD + 10 ** 9 + 3
def solve():
    n, m = map(int, input().split())
    x, y = map(int, input().split())
    ans = ""
    if x == n or x == 1 or y == m or y == 1:
        ans = "Alice"
    else:
        rest = n * m - 5
        if rest % 2 == 0:
            ans = "Bob"
        else:
            ans = "Alice"
    print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()