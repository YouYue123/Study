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
    n, q = map(int, input().split())
    a = list(map(int, input().split()))
    assert(len(a) == n)
    ops = []
    for i in range(q):
        op = list(map(int, input().split()))
        ops.append(op)
    mn_a, mx_a = min(a), max(a)
    mn_pq, mx_pq = [], []
    for i in range(n):
        heappush(mn_pq, (a[i], i))
        heappush(mx_pq, (-a[i], -i))
    cur_mn, cur_mx = mn_a, mx_a
    ans = []
    for op in ops:
        if op[0] == 1:
            _, p, v = op
            p -= 1
            a[p] = v
            heappush(mn_pq, (v, p))
            heappush(mx_pq, (-v, -p))
        else:
            _, x = op
            while mn_pq and a[mn_pq[0][1]] != mn_pq[0][0]:
                heappop(mn_pq)
            while mx_pq and a[-mx_pq[0][1]] != -mx_pq[0][0]:
                heappop(mx_pq)
            left, right = mn_pq[0][1], -mx_pq[0][1]
            cur_mn, cur_mx = a[mn_pq[0][1]], a[-mx_pq[0][1]]
            if cur_mn <= x and cur_mx >= x:
                while abs(left - right) > 1:
                    mid = (left + right) // 2
                    if a[mid] <= x:
                        left = mid
                    else:
                        right = mid
                ans.append(min(left, right) + 1)
            else:
                ans.append(-1)
    for i in range(len(ans)):
        print(ans[i])

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()