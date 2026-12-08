import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from math import isqrt


input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    g = [line.strip() for line in sys.stdin.readlines()]
    seed = g[0].split(" ")[-1]
    p_start = int(g[1].split(" ")[-1]) + 100000000000000
    p_len = int(g[2].split(" ")[-1])
    def char_at(p: int):
        L0 = len(seed)
        while p >= L0:
            q = p - L0
            N = (1 + isqrt(1 + 8 * q)) // 2 
            j = q - (N - 1) * N // 2             
            p = 2 * N - 2 - j
        return seed[p]
    print(''.join(char_at(p_start - 1 + k) for k in range(p_len)))

def main():
    solve()

main()