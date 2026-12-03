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
    ans = 0
    for c in g:
        ans += 1 if c == "(" else -1
    print(ans)
def main():
    solve()

main()