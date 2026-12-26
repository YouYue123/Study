import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD
def solve():
    n, k = list(map(int, input().split()))
    s = []
    for _ in range(n):
        x, h = list(map(int, input().split()))
        s.append(x + h)
    if s[-1] <= s[0]:
        print(0)
        return
    t =  s[0] + 1
    c = Counter()
    c[s[0]] = INF
    for i in range(1, n):
        if s[i] == t:
            t += 1
        if s[i] < s[-1] and c[s[i] - 1] > 0:
            c[s[i] - 1] -= 1
            c[s[i]] += 1
    # print("mn_cnt:",mn_cnt, "k:", k)
    ok = t > s[-1] and c[s[-1] - 1] > k
    print(s[-1] - s[0]) if ok else print(-1)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()