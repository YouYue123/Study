import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from datetime import datetime

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    g = [ x.rstrip() for x in sys.stdin.readlines() ]
    min_to_id_cnt = [ Counter() for _ in range(60) ]
    id_to_sleep_cnt = defaultdict(int)
    cur_id, prev_dt = "-", datetime.today()
    processed_logs = []
    for log in g:
        datetime_str = log[1:17]
        contents = log[19:].split(" ")
        format = '%Y-%m-%d %H:%M'
        dt = datetime.strptime(datetime_str, format)
        processed_logs.append((contents, dt))
    
    processed_logs.sort(key=lambda x : x[1])
    for contents, dt in processed_logs:
        # print(dt, contents)
        if contents[0] == "Guard":
            _, g_id, __, ___  = contents
            cur_id = g_id
        elif contents[0] == "wakes":
            id_to_sleep_cnt[cur_id] += (dt - prev_dt).seconds // 60
            from_min = prev_dt.minute
            to_min = dt.minute
            for min in range(from_min, to_min):
                min_to_id_cnt[min][cur_id] += 1
        elif contents[0] == "falls":
            prev_dt = dt
    ans_cnt, ans_id = 0, ""
    for id in id_to_sleep_cnt:
        cnt = id_to_sleep_cnt[id]
        if cnt > ans_cnt:
            ans_cnt = cnt
            ans_id = id
    ans_min, ans_cnt = 0, 0
    for min in range(60):
        for id in min_to_id_cnt[min]:
            if id != ans_id:
                continue
            freq = min_to_id_cnt[min][id]
            if freq > ans_cnt:
                ans_cnt = freq
                ans_min = min
    print(int(ans_id[1:]) * ans_min)

def main():
    solve()

main()