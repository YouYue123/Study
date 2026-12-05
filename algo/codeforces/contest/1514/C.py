import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7
MAX_N = 10** 5 + 1
primes = []
is_prime = [True] * (MAX_N + 1)
def sieve():
    is_prime[0] = False
    is_prime[1] = False
    for p in range(2, MAX_N + 1):
        if is_prime[p]:
            primes.append(p)
            cur = p
            while cur + p <= MAX_N:
                cur += p
                is_prime[cur] = False
sieve()

def solve():
    n = int(input())
    def get_factors(x: int):
        factors = set()
        for prime in primes:
            if prime > x:
                break
            if x % prime == 0:
                factors.add(prime)
                while x % prime == 0:
                    x //= prime
        return factors
    n_factors = get_factors(n)
    ans = []
    ans.append(1)
    cur_p = 1
    for num in range(2, n):
        ok = True
        for f in n_factors:
            if num % f == 0:
                ok = False
                break
        if ok:
            cur_p = (cur_p * num) % n
            ans.append(num)
    # print(ans)
    if cur_p % n != 1:
        ans.remove(cur_p % n)
    print(len(ans))
    for item in ans:
        print(item)






def main():
    solve()

main()
