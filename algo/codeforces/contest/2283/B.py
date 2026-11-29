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
    # 3 5 7
    # 001011101101011
    cnt = Counter()
    # visit = set()
    ans = n
    for i in range(n):
        ok = False
        for num in cnt:
            if a[i] % num == 0:
                cnt[num] += 1
                ok = True
        if not ok:
            cnt[a[i]] = 1
        # print(cnt)
    # print(cnt)
    for f in cnt:
        ans = min(ans, n - cnt[f])
    print(ans)



def main():
    T = int(input())
    for _ in range(T):
        solve()

main()