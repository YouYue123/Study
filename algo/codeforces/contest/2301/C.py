import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from math import inf, log2
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD + 10 ** 9 + 3
def solve():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    # 011, 101, k = 2
    # 0010, 0100, 1010, 1010, 1010, k = 3
    # 001, 010, 101, 110, k = 2
    # 0100, 0110, 1000, 1010, 1011, 1101, k = 2
    # 0000, 1000, 1011, 1100, 1110, 1110, k = 4
    max_d = max(a).bit_length()
    ans, mask = 0, 0
    for d in range(max_d - 1, -1, -1):
        nxt_mask = mask | (1 << d)
        if max(Counter([x & nxt_mask for x in a]).values()) >= k:
            mask = nxt_mask
        else:
            ans += 1 << d
    print(ans)
def main():
    T = int(input())
    for _ in range(T):
        solve()

main()