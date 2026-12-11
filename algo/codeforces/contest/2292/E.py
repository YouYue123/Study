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
    diff, r, cur_layer = a - 1, 0, 0
    while True:
        cost = (1 << cur_layer) - x
        if cost <= 0:
            diff -= cost * (k + 1)
            r += (k + 1)
        else:
            t = min(k + 1, diff // cost)
            r += t
            diff -= t * cost
            if t < k + 1:
                break
        cur_layer += 1
    print(a + r * x)
        

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()