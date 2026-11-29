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
    # find sub arr, which xor sum is equal
    total = 0
    pre = [0] * (n + 1)
    for i in range(n):
        pre[i + 1] = pre[i] ^ a[i]
        total ^= a[i]
    ok = False
    if total == 0:
        ok = True
    else:
        for i in range(n):
            for j in range(i + 1, n):
                left = pre[i + 1]
                mid = pre[j + 1] ^ pre[i + 1]
                right = pre[n] ^ pre[j + 1]
                if left == total and mid == total and right == total:
                    ok = True
                    break
            if ok:
                break
    print("YES") if ok else print("NO")
def main():
    T = int(input())
    for _ in range(T):
        solve()

main()