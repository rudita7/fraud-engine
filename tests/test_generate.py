import pytest
from fraud_engine.generate import generate
from collections import defaultdict
from datetime import timedelta
def test_shape():
    rows, keys = generate(seed=42, w=10, readings_per_account=10, n=5, num_accounts=10, num_frauds=3)
    assert isinstance(rows, list)
    assert isinstance(keys, set)

def test_seed():
    assert generate(seed=42) == generate(seed=42)
    assert generate(seed=42) != generate(seed=43)

def test_answer_key():
    rows, keys = generate(seed=42, num_accounts=10, num_frauds=3)
    assert len(keys) == 3
    account = []
    for row in rows:
        account.append(row["account_id"])
    assert keys.issubset(account)

def test_fraud_detection():
    n = 5
    w = 10
    rows, keys = generate(seed=42, w=w, readings_per_account=10, n=n, num_accounts=10, num_frauds=3)
    counts = defaultdict(list)
    for row in rows:
        if row["account_id"] in keys:
            counts[row["account_id"]].append(row["timestamp"])
    
    for account, times in counts.items():
        flag = False
        times = sorted(times)
        for i in range(len(times)-n+1):
            if times[i+n-1] - times[i] <= timedelta(minutes=w):
                flag =True
        assert flag
def test_valid_acc():
    n = 5
    w = 10
    rows, keys = generate(seed=42, w=w, readings_per_account=10, n=n, num_accounts=10, num_frauds=3)
    valid = defaultdict(list)
    for row in rows:
        if row["account_id"] not in keys:
            valid[row["account_id"]].append(row["timestamp"])

    for account, times in valid.items():
        flag = True
        times = sorted(times)
        for i in range(len(times)-n+1):
            if times[i+n-1] - times[i] <= timedelta(minutes=w):
                flag = False    
        assert flag

def test_check_counter_id():
    rows, keys = generate(seed=42, w=10, readings_per_account=10, n=5, num_accounts=10, num_frauds=3)
    for row in rows:
        flag = True
        if row["account_id"] == row["counterparty_id"]:
            flag = False
        assert flag

def test_transaction_id():
    rows, keys = generate(seed=42, w=10, readings_per_account=10, n=5, num_accounts=10, num_frauds=3)
    ids = set()
    for row in rows:
        flag = True
        if row["transaction_id"] in ids:
            flag = False
        else:
            ids.add(row["transaction_id"])
        assert flag

