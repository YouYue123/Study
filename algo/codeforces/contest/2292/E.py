import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    a, x, k = map(int, input().split())
    n = k + 1          # 最多 k+1 段
    B = a - 1          # 预算：总 cost 不能超过 a-1
    R = 0              # 存活轮数
    j = 0
    while True:
        c = (1 << j) - x          # 把一段从 j 轮加长到 j+1 轮的代价
        if c <= 0:
            B -= c * n            # 负代价：每段都加长，还能多攒预算
            R += n
        else:
            t = min(n, B // c)
            R += t
            B -= t * c
            if t < n:
                break             # 这一层都填不满，更高层更贵
        j += 1
    print(a + R * x)
        

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()