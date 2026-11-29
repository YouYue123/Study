import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7
# 先把不等式翻译成"哪些位必须是 1"，再找一组只影响局部的操作，从高到低贪心地逐位修正
def solve():
    n = int(input())
    d = n.bit_length() - 1
    # print(d)
    cur = 0
    for num in range(1, n + 1):
        cur ^= num
    ans = [0] * n
    for i in range(d + 1, 0, -1):
        if cur & (1 << i):
            continue
        cur ^= (1 << i) ^ (1 << (i - 1))
        ans[(1 << (i - 1)) - 1] = 1
    print(*ans)
    
    # 1 2 3 4 5 6
    # 001
    # 010
    # 011
    # 100
    # 101
    # k = (1 << bitwidth(n）) - 1
    # x ^ (2 * x)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()