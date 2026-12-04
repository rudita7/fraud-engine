
from collections import defaultdict
from datetime import datetime, timedelta
"""
Lookup takes as input a list of dictionaries from a CSV file. For a given account and a specific query time it returns as output
the number of transactions for that given account within the window frame at the given query time, inclusive of the transactions at the boundary values for window time.
It returns 0 for missing accounts and query times that exist beyond that which is recorded in the CSV file. 
"""

def lookup(transactions: list[dict], w: int=10, acc_id: str="ST001", query_time: datetime =datetime(2026, 8, 8, 10, 30, 0)) -> int:
    counts = defaultdict(list)
    for t in transactions:
        counts[t["account_id"]].append(t["timestamp"])
    for count in counts.values():
        count.sort()

    timestamps = counts[acc_id]
    if not timestamps:
        return 0
    l = 0 
    r = len(timestamps) - 1
    time = query_time - timedelta(minutes=w)
    rightindex = -1
    if query_time < timestamps[0]:
        return 0
    if query_time - timedelta(minutes=w) > timestamps[-1]:
        return 0
    while l <=r:
        mid = (l+r)//2
        if timestamps[mid] <= query_time:
            rightindex = mid
            l = mid + 1
        else:
            r = mid -1
        
    r = rightindex
    l = 0
    mid = (l+r)//2
    leftindex = -1
    while l <= r:
        mid = (l+r)//2
        if timestamps[mid] < time:
            l = mid + 1
        elif timestamps[mid] >= time:
            leftindex = mid
            r = mid -1
    count = rightindex - leftindex + 1
    return count


        