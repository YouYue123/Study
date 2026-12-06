import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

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
    # print(coords)
    # print(mn_x, mx_x, mn_y, mx_y)
    def get_mn_dist(x: int, y: int):
        mn_dist, cnt, ans_idx = MOD, 0, -1
        for idx in range(len(coords)):
            c_x, c_y = coords[idx]
            dist = abs(x - c_x) + abs(y - c_y)
            if dist == mn_dist:
                cnt += 1
            elif dist < mn_dist:
                mn_dist = dist
                cnt = 1
                ans_idx = idx
        return ans_idx if cnt == 1 else -1
    def is_valid_coord(x: int, y: int):
        # print(x, y)
        return x != mx_x and x != mn_x and y != mx_y and y != mn_y
    cnt = defaultdict(int)
    for i in range(mn_x, mx_x + 1):
        for j in range(mn_y, mx_y + 1):
            idx = get_mn_dist(i, j)
            if idx > 0 and is_valid_coord(coords[idx][0], coords[idx][1]):
                cnt[idx] += 1
    
    print(max(cnt.values()))



            
def main():
    solve()

main()