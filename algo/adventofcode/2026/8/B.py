import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    g = [ line.rstrip().lstrip() for line in sys.stdin.readlines() ]
    seed = g[0].split(" ")[-1]
    p_start, p_len = int(g[1].split(" ")[-1]) + 100000000000000, int(g[2].split(" ")[-1])
    cur, i = seed, 0
    while len(cur) < p_start + p_len:
        cur_len = i + 1
        nxt = cur[i : i + cur_len][::-1]
        cur += nxt
        i += 1
        # print(len(cur))
    print(cur[p_start - 1 : p_start + p_len - 1])
def main():
    solve()

main()