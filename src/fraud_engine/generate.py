
from datetime import datetime, timedelta
from random import Random

def generate(seed=42, w=10, readings_per_account=10, n=5, num_accounts=10, num_frauds=3):
    account_id = []
    rng = Random(seed)
    for i in range(1, num_accounts+1):
        account_id.append(f"ST{i:03d}")
        
    answer_key = set()
    answer_key.update(rng.sample(account_id, num_frauds))

    start = datetime(2026, 8, 8, 10, 0, 0)
    rows = []
    counter = 1
    for account in account_id:
        current = start
        times = []
        others = [a for a in account_id if a != account]
        if account in answer_key:
            for _ in range(readings_per_account):
                current  += timedelta(minutes=rng.randint(1, w//n))
                times.append(current)
        else:
            for _ in range(readings_per_account):
                current  += timedelta(minutes=rng.randint(w+1, w*10))
                times.append(current)
            
        for t in times:
            rows.append(
                {
                    "transaction_id": f"T{counter:03d}",
                    "account_id": account, 
                    "counterparty_id": f"{rng.choice(others)}",
                    "timestamp": t,
                    "amount": round(rng.uniform(0,1000), 2)
                }
                )
            counter += 1

    return (rows, answer_key)
    

