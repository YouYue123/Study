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
    # 141 * 141
    ans = 0
    def is_valid(i: int, j: int):
        return i >= 0 and i < m and j >= 0 and j < n and g[i][j] == "#"
    for i in range(m):
        for j in range(n):
            for d in range(1, min(m, n)):
                i_1, j_1 = i, j
                i_2, j_2 = i, j + d
                i_3, j_3 = i + d, j + d
                i_4, j_4 = i + d, j
                for diff in range(d):
                    r_i_1, r_j_1 = i_1, j_1 + diff
                    r_i_2, r_j_2 = i_2 + diff, j_2
                    r_i_3, r_j_3 = i_3, j_3 - diff
                    r_i_4, r_j_4 = i_4 - diff, j_4
                    if is_valid(r_i_1, r_j_1) and is_valid(r_i_2, r_j_2) and is_valid(r_i_3, r_j_3) and is_valid(r_i_4, r_j_4):
                        ans += 1
    # for i in range(m):
    #     for j in range(n):
    #         if g[i][j] != "#":
    #             continue
    #         for d in range(1, min(m, n)):
    #             i_2, j_2 = i + d, j + d
    #             if i_2 >= m or j_2 >= n:
    #                 break
    #             if g[i_2][j] == "#" and g[i][j_2] == "#" and g[i_2][j_2] == "#":
    #                 ans += 1
    print(ans)
def main():
    solve()

main()