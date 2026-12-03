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
    a = n // 2
    b = n - n // 2
    print(a * b)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()