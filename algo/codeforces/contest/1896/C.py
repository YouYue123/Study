import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n, x = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    assert(len(a) == n)
    assert(len(b) == n)
    a_tuple = [ (a[i], i) for i in range(n)]
    a_tuple.sort(reverse=True)
    a_tuple[x:] = reversed(a_tuple[x:])
    b.sort()
    b[:x] = reversed(b[:x])
    ans = [0] * n
    for i in range(n):
        _, idx = a_tuple[i]
        ans[idx] = b[i]
    cnt = 0
    for i in range(n):
        if a[i] > ans[i]:
            cnt += 1
    if cnt == x:
        print("YES")
        print(*ans)
    else:
        print("NO")

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()