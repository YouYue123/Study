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
    assert(n == len(a))
    print("YES") if a[0] < a[-1] else print("NO")
    # 7 9 8 5 4 3 2 6
def main():
    T = int(input())
    for _ in range(T):
        solve()

main()