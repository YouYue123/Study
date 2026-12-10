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
    s = input().rstrip().lstrip()
    assert(n == len(s))
    alt = all(s[i] != s[i + 1] for i in range(n - 1))
    print("YES") if n % 2 == 0 and not alt else print("NO")

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()