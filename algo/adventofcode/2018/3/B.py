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
    for r in g:
        _, __, coord, dim = r.split(" ")
        y, x = [ int(item) for item in coord[: -1].split(",") ]
        w, h = [ int(item) for item in dim.split("x") ]
        for i in range(x, x + h):
            for j in range(y, y + w):
                if m[i][j] == 0:
                    m[i][j] = 1
                elif m[i][j] != -1:
                    m[i][j] = -1
    # print(m)
    # [
    #     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 
    #     [0, 0, 0, 1, 1, 1, 1, 0, 0, 0], 
    #     [0, 0, 0, 1, 1, 1, 1, 0, 0, 0], 
    #     [0, 1, 1, -1, -1, 1, 1, 0, 0, 0], 
    #     [0, 1, 1, -1, -1, 1, 1, 0, 0, 0], 
    #     [0, 1, 1, 1, 1, 1, 1, 0, 0, 0], 
    #     [0, 1, 1, 1, 1, 1, 1, 0, 0, 0], 
    #     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 
    #     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 
    #     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
    for r in g:
        id, __, coord, dim = r.split(" ")
        y, x = [ int(item) for item in coord[: -1].split(",") ]
        w, h = [ int(item) for item in dim.split("x") ]
        ok = True
        # print("id:", id)
        for i in range(x, x + h):
            for j in range(y, y + w):
                if m[i][j] == -1:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            print(id)
            return
            
def main():
    solve()

main()