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
    a = [0] * n
    segs = []
    for _ in range(m):
        l, r = map(int, input().split())
        l -= 1 
        r -= 1
        segs.append([l, r])
    q = int(input())
    actions = []
    for _ in range(q):
        x = int(input())
        x -= 1
        actions.append(x)
    def is_valid (x: int) -> bool:
        pre = [0] * (n + 1)
        cur = [0] * n
        for i in range(x):
            cur[actions[i]] = 1
        for i in range(n):
            pre[i + 1] = cur[i] + pre[i]
        for i in range(m):
            l, r = segs[i]
            cnt_1 = pre[r + 1] - pre[l]
            total = r - l + 1
            if cnt_1 > total - cnt_1:
                return True
        return False
    left, right = -1, q + 1
    while left + 1 < right:
        mid = left + (right - left) // 2
        if is_valid(mid):
            right = mid
        else:
            left = mid
    ans = right
    if right == q + 1:
        ans = -1
    print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()