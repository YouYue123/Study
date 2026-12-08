import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    k = int(input())
    b = list(map(int, input().split()))
    assert(len(b) == k)
    def build(s: list[int]):
        tmp = []
        for i in range(len(s)):
            cur, cnt = s[i], 1
            while cur % m == 0:
                cnt *= m
                cur //= m
            if tmp and tmp[-1][0] == cur:
                tmp[-1][1] += cnt
            else:
                tmp.append([cur, cnt])
        return tmp
    # 8 3
    # 3 9 6 3 12 12 36 12
    # 
    # 16
    # 9 3 2 2 2 3 4 12 4 12 4 12 4 12 4 4
    a_t = build(a)
    b_t = build(b)
    # print("a_t", a_t)
    # print("b_t", b_t)
    print("YES") if a_t == b_t else print("NO")


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()