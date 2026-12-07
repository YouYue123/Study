import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from enum import Enum

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    s = [ line.rstrip().lstrip().split(" ") for line in sys.stdin.readlines() ]
    coord = defaultdict(tuple[int, int])
    all_rep = set()
    g_1, g_2 = defaultdict(list), defaultdict(int)
    q = deque()
    for row in s:
        u = row[0]
        all_rep.add(u)
        if "," in row[-1]:
            x, y = [ int(x) for x in row[-1].split(",") ]
            coord[u] = (x, y)
            q.append(u)
        elif "from" in row[-2]:
            v = row[-1]
            x_delta, y_delta = [ int(x) for x in row[-3].split(",") ]
            g_1[v].append((u, (x_delta, y_delta)))
            all_rep.add(v)
        elif "and" in row[-2]:
            v_1, v_2 = row[-1], row[-3]
            g_2[(v_1, v_2)] = u
            g_2[(v_2, v_1)] = u
            all_rep.add(v_1)
            all_rep.add(v_2)
    # print(g_2)
    while q:
        u_1 = q.popleft()
        x_1, y_1 = coord[u_1]
        for v, (x_delta, y_delta) in g_1[u_1]:
            coord[v] = (x_1 + x_delta, y_1 + y_delta)
            q.append(v)
        for u_2 in all_rep:
            if u_1 in coord and u_2 in coord and (u_1, u_2) in g_2:
                x_2, y_2 = coord[u_2]
                v = g_2[(u_1, u_2)]
                coord[v] = ((x_1 + x_2) // 2, (y_1 + y_2) // 2)
                q.append(v)
    # print(coord)
    print(coord["SHOVEL"])
        
        

def main():
    solve()

main()