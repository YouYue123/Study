import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    g = input().rstrip()
    f = 0
    for i in range(len(g)):
        c = g[i]
        f += 1 if c == "(" else -1
        if f == -1:
            ans = i + 1
            break
    print(ans)
def main():
    solve()

main()