import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    l, a, b = map(int, input().split())
    cur = a % l
    visit_a = [ False ] * l
    visit_b = [ False ] * l
    while True:
         visit_a[cur] = True
         cur = (cur + a) % l
         if visit_a[cur]:
            break
    cur = b % l
    while True:
        visit_b[cur] = True
        cur = (cur + b) % l
        if visit_b[cur]:
            break
    ans = 0
    for i in range(0, l):
        ans += 1 if visit_a[i] and visit_b[i] else 0
    print(ans)


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()