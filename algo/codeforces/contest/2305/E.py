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
    n = int(input())
    commands = []
    for i in range(n):
        commands.append(input().strip().split(" "))
    a, b, swap = 0, 0, 0
    cnt = defaultdict(int)
    cnt[(0, 0, 0)] = 1
    ans = 0
    # A B
    # A + 1, B - 1
    # B - 1, A + 1
    # B, A
    # A, B
    for i in range(n):
        c = commands[i]
        if c[0] == "T":
            x = int(c[1])
            a += x
            b -= x
        else:
            a, b = b, a
            swap ^= 1
        # print("a:", a, "b:", b)
        ans += cnt[(a, b, swap)]
        cnt[(a, b, swap)] += 1
    print(ans)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()