import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    cnt = defaultdict(int)
    while True:
        try:
            num = int(input())
            cnt[num] += 1
        except:
            break
    arr = []
    for k, c in cnt.items():
        arr.append((k, c))
    arr.sort(key=lambda x : -x[1])
    print(arr[0][0] * arr[1][0] * arr[2][0])

def main():
    solve()

main()