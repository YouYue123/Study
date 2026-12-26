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
    s = input().strip()
    assert(len(s) == n)
    o_cnt, has_w, has_l = 0, False, False
    # can we take 0, 1 changes to get a wl at suffix
    wl_ok = [ False ] * 2
    for i in range(n):
        if s[i] == "o":
            o_cnt += 1
    ans = 0
    for i in range(n - 1, -1, -1):
        # print("i:", i, wl_ok)
        if i < n - 2:
            if wl_ok[0] == True:
                ans = max(ans, 2 + min(i + 1, o_cnt + k))
            elif wl_ok[1] == True and k >= 1:
                ans = max(ans, 2 + min(i + 1, o_cnt + k - 1))
            elif k >= 2:
                ans = max(ans, 2 + min(i + 1, o_cnt + k - 2))
        if s[i] == "w":
            if has_l:
                wl_ok[0] = True
            if i < n - 1:
                wl_ok[1] = True
        else:
            if has_l:
                wl_ok[1] = True
            if s[i] == "l":
                has_l = True
            elif s[i] == "o":
                o_cnt -= 1
        
    if ans == 2:
        ans = 0
    print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()