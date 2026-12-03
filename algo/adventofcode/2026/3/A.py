import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    g = [ line.rstrip() for line in sys.stdin.readlines() ]
    m, n = len(g), len(g[0])
    ans = 0
    for i in range(m):
        for j in range(n):
            if g[i][j] != "#":
                continue
            for d in range(1, min(m, n)):
                i_2, j_2 = i + d, j + d
                if i_2 >= m or j_2 >= n:
                    break
                if g[i_2][j] == "#" and g[i][j_2] == "#" and g[i_2][j_2] == "#":
                    ans += 1
    print(ans)
def main():
    solve()

main()