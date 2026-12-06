import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n = int(input())
    a = input().rstrip().lstrip()
    assert(len(a) == n)
    # AABB
    first_a, last_b = n, -1
    for i in range(n):
        if a[i] == "B":
            last_b = i
        if a[i] == "A":
            first_a = min(first_a, i)
    ans = max(last_b - first_a, 0)
    print(ans)
    

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()