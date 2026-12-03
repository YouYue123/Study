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
    a = list(map(int, input().split()))
    assert(len(a) == n)
    a.sort()
    x, y = 0, 2 ** a[-1]
    for i in range(n - 2, -1, -1):
        if x < y:
            x += 2 ** a[i]
        else:
            y += 2 ** a[i]
    print(x * y)
        
    
def main():
    T = int(input())
    for _ in range(T):
        solve()

main()