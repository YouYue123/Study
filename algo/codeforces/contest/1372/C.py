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
    # 3 2 4 5 1 6 7
    sorted_a = sorted(a)
    def is_valid(arr):
        for i in range(len(arr) - 1):
            if arr[i] + 1 != arr[i + 1]:
                return False
        return True
    if sorted_a == a:
        print(0)
    else:
        not_eq = []
        for i in range(n):
            if sorted_a[i] != a[i]:
                not_eq.append(i)
        # print(not_eq)
        # print(eq)
        print(1) if is_valid(not_eq) else print(2)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()