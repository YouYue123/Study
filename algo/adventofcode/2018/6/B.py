import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7
MX_DIST = 9999
def solve():
    g = [ 
        x.rstrip().lstrip().split(",") 
        for x in sys.stdin.readlines() 
    ]
    mn_x, mx_x, mn_y, mx_y = 1000, -1000, 1000, -1000
    coords = []
    for x_str, y_str in g:
        x, y = int(x_str), int(y_str)
        mn_x = min(mn_x, x)
        mx_x = max(mx_x, x)
        mn_y = min(mn_y, y)
        mx_y = max(mx_y, y)
        coords.append((x, y))

    def is_valid(x: int, y: int):
        acc_dist = 0
        for idx in range(len(coords)):
            c_x, c_y = coords[idx]
            dist = abs(x - c_x) + abs(y - c_y)
            acc_dist += dist
            if acc_dist > MX_DIST:
                return False
        return True

    ans = 0
    for i in range(mn_x - MX_DIST, mx_x + MX_DIST + 1):
        for j in range(mn_y - MX_DIST, mx_y + MX_DIST + 1):
            if is_valid(i, j):
                ans += 1
    
    print(ans)



            
def main():
    solve()

main()