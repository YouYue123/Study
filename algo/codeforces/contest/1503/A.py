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
    a = str(input()).rstrip()
    assert(len(a) == n)
    ans_a = []
    ans_b = []
    if a[0] != "0" and a[-1] != "0":
        cnt = Counter(a)
        cur, cur_cnt = "(", 0
        if cnt["0"] % 2 == 0:
            for i in range(n):
                if a[i] == "1":
                    if cur_cnt < cnt["1"] // 2:
                        ans_a.append("(")
                        ans_b.append("(")
                    else:
                        ans_a.append(")")
                        ans_b.append(")")
                    cur_cnt += 1
                else:
                    ans_a.append(cur)
                    cur = "(" if cur == ")" else ")"
                    ans_b.append(cur)
    if ans_a:
        print("YES")
        print(''.join(x for x in ans_a))
        print(''.join(x for x in ans_b))
    else:
        print("NO")
                    
    # 101101
    # 1001101101
    # 1100
    # (())
    # ()
    # for i in range(n):
    #     if a[i] == "1":


def main():
    T = int(input())
    for _ in range(T):
        solve()

main()