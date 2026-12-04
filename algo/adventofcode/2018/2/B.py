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
    n = len(g)
    def dist (a: str, b: str):
        assert(len(a) == len(b))
        ans = 0
        for i in range(len(a)):
            if a[i] != b[i]:
                ans += 1
        return ans
    
    for i in range(n):
        for j in range(i + 1, n):
            if dist(g[i], g[j]) == 1:
                ans = ""
                for k in range(len(g[i])):
                    if g[i][k] == g[j][k]:
                        ans += g[i][k]
                print(ans)
                return
            
def main():
    solve()

main()