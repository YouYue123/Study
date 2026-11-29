import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise, accumulate
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7
N = 200000
pref = [
    list(
        accumulate(
            ((i >> b) & 1 for i in range(N + 1)), 
            initial=0
        )
    ) 
    for b in range(18)
]
def solve():
    l, r = map(int, input().split())
    # 1, 2
    # 01
    # 10
    # 2, 8
    # 0010
    # 0011
    # 0100
    # 0101
    # 0110
    # 0111
    # 1000
    # 4, 5
    # 100
    # 101
    d = r.bit_length()
    # cnt = [0] * (d + 1)
    # # print(1 & ())
    # # for i in range(d, 0, -1):
    # for num in range(l, r + 1):
    #     cur_d = num.bit_length()
    #     while cur_d >= 0:
    #         if num & (1 << cur_d) > 0:
    #             cnt[cur_d] += 1
    #         cur_d -= 1
    best = max(pref[b][r + 1] - pref[b][l] for b in range(18))
    print(r - l + 1 - best)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()