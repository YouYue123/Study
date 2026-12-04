import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    g = [ x.rstrip() for x in sys.stdin.readlines() ]
    m = [ [0] * 1000 for _ in range(1000) ]
    ans = 0
    for r in g:
        _, __, coord, dim = r.split(" ")
        # print(coord, dim)
        y, x = [ int(item) for item in coord[: -1].split(",") ]
        w, h = [ int(item) for item in dim.split("x") ]
        # print(y, x, w, h)
        for i in range(x, x + h):
            for j in range(y, y + w):
                if m[i][j] == 0:
                    m[i][j] = 1
                elif m[i][j] != -1:
                    m[i][j] = -1
                    ans += 1
    print(ans)
            
def main():
    solve()

main()