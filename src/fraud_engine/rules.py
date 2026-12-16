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


def score(transactions, n=5, w=10):
    accounts = defaultdict(list)
    for account, timestamp in transactions:
        accounts[account].append(timestamp)

    for account, time in accounts.items():
        accounts[account] = sorted(time)
    output = defaultdict(int)
    for account, time in accounts.items():
        l = 0
        output[account] = 0
        while len(time) > l + n -1:
            r = l + n - 1
            gap = time[r] - time[l]
            if gap <= timedelta(minutes=w):
                output[account] += 1
                timestamp = time[l]
                while l < len(time) and time[l] <= timestamp + timedelta(minutes=w):
                    l += 1 
            elif gap > timedelta(minutes=w):
                l += 1

    return output
def time_gen(transactions, n=5, w=10):
    accounts = defaultdict(list)
    for account, timestamp in transactions:
        accounts[account].append(timestamp)
    for account, time in accounts.items():
        accounts[account] = sorted(time)
    output = defaultdict(list)
    for account, time in accounts.items():
        l = 0
        while len(time) > l + n -1:
            r = l + n -1
            gap = time[r] - time[l]
            if gap <= timedelta(minutes=w):
                output[account].append(time[l])
                timestamp = time[l]
                while l < len(time) and time[l] <= timestamp + timedelta(minutes=w):
                    l += 1 
            elif gap > timedelta(minutes=w):
                l += 1
    return output    


def risk_gen(output, k=3):
    sorted_output = dict(sorted(output.items()))
    sorted_bursts = dict(sorted(sorted_output.items(), key=lambda item:item[1], reverse=True))
    answer = []
    n = 0
    for key, value in sorted_bursts.items():
        if n == k:
            break
        answer.append(key)
        n += 1

    return answer
        






    
    
    
