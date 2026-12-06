import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n, a, b = map(int, input().split())
    ans = []
    left, right = 1, n
    if abs(a - b) <= 1 and a + b <= n - 2:
        order = 0 if a > b else 1 # 0 for U, 1 for D
        while left <= right:
            if order == 0:
                ans.append(left)
                left += 1
            else:
                ans.append(right)
                right -= 1
            if order == 0 and a > 0:
                order = 1
                a -= 1
            elif order == 1 and b > 0:
                order = 0
                b -= 1
    if ans:
        print(*ans)
    else:
        print(-1)




def main():
    T = int(input())
    for _ in range(T):
        solve()

main()