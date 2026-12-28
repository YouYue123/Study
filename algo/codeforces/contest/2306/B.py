import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    n, m, l_1, r_1, l_2, r_2 = map(int, input().split())
    # 4 2 2 4 2 5 -> Cat
    # 4 2 -> 1 4 -> 3 1 -> 0 3 -> 2 0 
    # 5 2 2 4 2 5 -> Fish
    # 5 2 -> 2 4 -> 4 1 -> 1 3 -> 3 0
    if n < l_1 + 1:
        print("Cat")
        return
    elif m + l_1 < l_2 + 1:
        print("Fish")
        return
    
    if l_1 < l_2:
        print("Fish")
    elif l_2 < l_1:
        print("Cat")
    else:
        # l_1 == l_2
        if n - m > l_1:
            print("Fish")
        else:
            print("Cat")
def main():
    T = int(input())
    for _ in range(T):
        solve()

main()