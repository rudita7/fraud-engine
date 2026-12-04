
from datetime import datetime
from collections import defaultdict
from fraud_engine.lookup import lookup
import pytest
def test_match_timestamp():
    transactions = [
    {"transaction_id": "T001", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 0, 0), "amount": 100.0},
    {"transaction_id": "T002", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 19, 0), "amount": 200.0},
    {"transaction_id": "T003", "account_id": "ST002", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 10, 0), "amount": 150.0},
    {"transaction_id": "T004", "account_id": "ST003", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 15, 0), "amount": 250.0},
    {"transaction_id": "T005", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 28, 0), "amount": 120.0},
    {"transaction_id": "T006", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 36, 0), "amount": 130.0},
    {"transaction_id": "T007", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 40, 0), "amount": 140.0},
    {"transaction_id": "T008", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 45, 0), "amount": 160.0},
    {"transaction_id": "T009", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 50, 0), "amount": 170.0},
]
    counts = defaultdict(list)
    for t in transactions:
        counts[t["account_id"]].append(t["timestamp"])

    for count in counts.values():
        count.sort()

    assert lookup(transactions, w=10, acc_id="ST001", query_time=datetime(2026, 8, 8, 10, 30, 0)) == 1
    assert lookup(transactions, w=10, acc_id="ST001", query_time=datetime(2026, 8, 8, 10, 35, 0)) == 1
    assert lookup(transactions, w=10, acc_id="ST001", query_time=datetime(2026, 8, 8, 10, 40, 0)) == 2
    assert lookup(transactions, w=10, acc_id="ST001", query_time=datetime(2026, 8, 8, 10, 25, 0)) == 1

def test_window_mins():
    transactions = [
    {"transaction_id": "T001", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 0, 0), "amount": 100.0},
    {"transaction_id": "T002", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 19, 0), "amount": 200.0},
    {"transaction_id": "T003", "account_id": "ST002", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 10, 0), "amount": 150.0},
    {"transaction_id": "T004", "account_id": "ST003", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 15, 0), "amount": 250.0},
    {"transaction_id": "T005", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 34, 0), "amount": 120.0},
    {"transaction_id": "T006", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 35, 0), "amount": 130.0},
    {"transaction_id": "T007", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 40, 0), "amount": 140.0},
    {"transaction_id": "T008", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 45, 0), "amount": 160.0},
    {"transaction_id": "T009", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 11, 0, 0), "amount": 170.0},
]
    assert lookup(transactions, w=10, acc_id="ST001", query_time=datetime(2026, 8, 8, 10, 45, 0)) == 3

def test_no_transactions():
    transactions = [
        {"transaction_id": "T001", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 0, 0), "amount": 100.0},
        {"transaction_id": "T002", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 19, 0), "amount": 200.0},
        {"transaction_id": "T003", "account_id": "ST002", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 19, 0), "amount": 150.0},
        {"transaction_id": "T004", "account_id": "ST003", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 15, 0), "amount": 250.0},
        {"transaction_id": "T005", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 28, 0), "amount": 120.0},
        {"transaction_id": "T006", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 36, 0), "amount": 130.0},
        {"transaction_id": "T007", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 40, 0), "amount": 140.0},
        {"transaction_id": "T008", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 45, 0), "amount": 160.0},
        {"transaction_id": "T009", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 50, 0), "amount": 170.0},
    ]
    assert lookup(transactions, w=10, acc_id="ST002", query_time=datetime(2026, 8, 8, 10, 18, 0)) == 0

def test_no_transactions_for_account():
    transactions = [
        {"transaction_id": "T001", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 0, 0), "amount": 100.0},
        {"transaction_id": "T002", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 19, 0), "amount": 200.0},
        {"transaction_id": "T003", "account_id": "ST002", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 10, 0), "amount": 150.0},
        {"transaction_id": "T004", "account_id": "ST003", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 15, 0), "amount": 250.0},
        {"transaction_id": "T005", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 28, 0), "amount": 0.0},
        {"transaction_id": "T006", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 36, 0), "amount": 130.0},
        {"transaction_id": "T007", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 40, 0), "amount": 140.0},
        {"transaction_id": "T008", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 45, 0), "amount": 160.0},
        {"transaction_id": "T009", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 50, 0), "amount": 170.0},
    ]
    assert lookup(transactions, w=10, acc_id="ST004", query_time=datetime(2026, 8, 8, 10, 30, 0)) == 0

def test_empty_transactions():
    transactions = []
    assert lookup(transactions, w=10, acc_id="ST001", query_time=datetime(2026, 8, 8, 10, 30, 0)) == 0
def test_query_time_greater():
    transactions = [
        {"transaction_id": "T001", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 0, 0), "amount": 100.0},
        {"transaction_id": "T002", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 19, 0), "amount": 200.0},
        {"transaction_id": "T003", "account_id": "ST002", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 10, 0), "amount": 150.0},
        {"transaction_id": "T004", "account_id": "ST003", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 15, 0), "amount": 250.0},
        {"transaction_id": "T005", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 28, 0), "amount": 120.0},
        {"transaction_id": "T006", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 36, 0), "amount": 130.0},
        {"transaction_id": "T007", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 40, 0), "amount": 140.0},
        {"transaction_id": "T008", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 45, 0), "amount": 160.0},
        {"transaction_id": "T009", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 50, 0), "amount": 170.0},
    ]
    assert lookup(transactions, w=10, acc_id="ST001", query_time=datetime(2026, 8, 8, 10, 55, 0)) == 2
    assert lookup(transactions, w=10, acc_id="ST001", query_time=datetime(2026, 8, 8, 11, 0, 0)) == 1
    assert lookup(transactions, w=10, acc_id="ST001", query_time=datetime(2026, 8, 8, 11, 1, 0)) == 0

def test_query_time_less():
    transactions = [
        {"transaction_id": "T001", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 0, 0), "amount": 100.0},
        {"transaction_id": "T002", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 19, 0), "amount": 200.0},
        {"transaction_id": "T003", "account_id": "ST002", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 10, 0), "amount": 150.0},
        {"transaction_id": "T004", "account_id": "ST003", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 15, 0), "amount": 250.0},
        {"transaction_id": "T005", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 28, 0), "amount": 120.0},
        {"transaction_id": "T006", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 36, 0), "amount": 130.0},
        {"transaction_id": "T007", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 40, 0), "amount": 140.0},
        {"transaction_id": "T008", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 45, 0), "amount": 160.0},
        {"transaction_id": "T009", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 50, 0), "amount": 170.0},
    ]
    assert lookup(transactions, w=10, acc_id="ST001", query_time=datetime(2026, 8, 8, 9, 50, 0)) == 0
    assert lookup(transactions, w=10, acc_id="ST001", query_time=datetime(2026, 8, 8, 9, 59, 0)) == 0
    assert lookup(transactions, w=10, acc_id="ST002", query_time=datetime(2026, 8, 8, 10, 9, 0)) == 0
    assert lookup(transactions, w=10, acc_id="ST003", query_time=datetime(2026, 8, 8, 10, 14, 0)) == 0

