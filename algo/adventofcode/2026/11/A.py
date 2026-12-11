import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    g = [ line.strip() for line in sys.stdin.readlines() ]
    instructions = []
    cur = 2026
    def apply_op(num: int, op: str, apply_num: int):
        if op == "+":
            return num + apply_num
        elif op == "-":
            return num - apply_num
    for r in g:
        items = r.split(" ")
        op = items[3]
        a, b = items[2], items[4]
        a = cur if a == "acc" else int(a)
        b = cur if b == "acc" else int(b)
        if "if" in r:
            cond = int(items[-1])
            if ">" in r:
                if cur > cond:
                    cur = apply_op(a, op, b)
            elif "<" in r:
                if cur < cond:
                    cur = apply_op(a, op, b)
        else:
            cur = apply_op(a, op, b)
    print(cur)

            
def main():
    solve()

main()