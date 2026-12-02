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
    assert(len(a) == m)
    cnt = defaultdict(int)
    max_d = 64
    for num in a:
        for d in range(max_d):
            if num & (1 << d):
                cnt[d] += 1
    # print(cnt[5])
    # 1 1 32
    # 000001
    # 000001
    # 100000
    # 10
    # 001010
    ans, pre = 0, max_d + 1
    for d in range(max_d):
        # print("d:", d, "cnt[d]:", cnt[d])
        if n & (1 << d):
            if cnt[d] == 0:
                pre = min(d, pre)
            else:
                cnt[d] -= 1
        # print("left", cnt[d])
        if cnt[d] > 0 and pre != max_d + 1:
            ans += d - pre
            pre = max_d + 1
            cnt[d] -= 1
        cnt[d + 1] += cnt[d] // 2
    # print(pre)
    print(ans if pre == max_d + 1 else -1)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()