from datetime import datetime, timedelta
from collections import defaultdict


def flag(transactions, n=5, w=10):
    counts = defaultdict(list)
    for account, time in transactions:
        counts[account].append(time)

    for accounts in counts:
        counts[accounts] = sorted(counts[accounts])
    flagged = set()
    for account, times in counts.items():
        l = 0
        for r in range(len(times)):
            if r-l+1 == n:
                gap = times[r] - times[l]
                if gap <= timedelta(minutes=w):
                    flagged.add(account)
                l += 1
    
    return flagged 



    
