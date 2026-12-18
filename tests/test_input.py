import pytest
from datetime import datetime
from collections import defaultdict
from fraud_engine.input import build_input

def test_build_input():
    rows = [
        {"transaction_id": "T001", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 0, 0), "amount": 100.0},
        {"transaction_id": "T002", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 1, 0), "amount": 200.0},
        {"transaction_id": "T003", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 2, 0), "amount": 200.0},
        {"transaction_id": "T004", "account_id": "ST001", "counterparty_id": "ST004", "timestamp": datetime(2026, 8, 8, 10, 3, 0), "amount": 300.0},
        {"transaction_id": "T005", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 4, 0), "amount": 100.0},
        {"transaction_id": "T006", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 7, 0), "amount": 100.0},
        {"transaction_id": "T007", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 11, 0), "amount": 50.0},
        {"transaction_id": "T008", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 14, 0), "amount": 150.0},
        {"transaction_id": "T009", "account_id": "ST001", "counterparty_id": "ST004", "timestamp": datetime(2026, 8, 8, 10, 16, 0), "amount": 100.0},
        {"transaction_id": "T010", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 17, 0), "amount": 200.0},
        {"transaction_id": "T011", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 19, 0), "amount": 100.0},
    ]
    starts = defaultdict(list)
    starts["ST001"] = [datetime(2026, 8, 8, 10, 0, 0), datetime(2026, 8, 8, 10, 11, 0)]
    result = build_input(rows, starts)
    assert len(result) == 2
    alert = result[0]
    assert alert["alert_id"] == "A001"
    assert alert["account_id"] == "ST001"
    assert alert["rule_fired"] == "velocity"
    assert alert["amount"] == 1000.0
    assert alert["timestamp"] == datetime(2026, 8, 8, 10, 0 ,0)
    assert alert["engine_score"] == pytest.approx(1/15)
    alert = result[1]
    assert alert["alert_id"] == "A002"
    assert alert["account_id"] == "ST001"
    assert alert["rule_fired"] == "velocity"
    assert alert["amount"] == 600.0
    assert alert["timestamp"] == datetime(2026, 8, 8, 10, 11 ,0)
    assert alert["engine_score"] == 0
    
def test_build_input_diff_accounts():
    rows = [
                {"transaction_id": "T001", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 0, 0), "amount": 100.0},
                {"transaction_id": "T002", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 1, 0), "amount": 200.0},
                {"transaction_id": "T003", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 2, 0), "amount": 200.0},
                {"transaction_id": "T004", "account_id": "ST001", "counterparty_id": "ST004", "timestamp": datetime(2026, 8, 8, 10, 3, 0), "amount": 300.0},
                {"transaction_id": "T005", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 4, 0), "amount": 100.0},
                {"transaction_id": "T006", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 7, 0), "amount": 100.0},
                {"transaction_id": "T007", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 11, 0), "amount": 50.0},
                {"transaction_id": "T008", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 14, 0), "amount": 150.0},
                {"transaction_id": "T009", "account_id": "ST001", "counterparty_id": "ST004", "timestamp": datetime(2026, 8, 8, 10, 16, 0), "amount": 100.0},
                {"transaction_id": "T010", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 17, 0), "amount": 200.0},
                {"transaction_id": "T011", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 19, 0), "amount": 100.0},
                {"transaction_id": "T012", "account_id": "ST002", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 5, 0), "amount": 500.0},
                {"transaction_id": "T013", "account_id": "ST002", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 6, 0), "amount": 500.0},
            ]

    starts = defaultdict(list)
    starts["ST001"] = [datetime(2026, 8, 8, 10, 0, 0), datetime(2026, 8, 8, 10, 11, 0)]
    result = build_input(rows, starts)
    assert len(result) == 2
    alert = result[0]
    assert alert["alert_id"] == "A001"
    assert alert["account_id"] == "ST001"
    assert alert["rule_fired"] == "velocity"
    assert alert["amount"] == 1000.0
    assert alert["timestamp"] == datetime(2026, 8, 8, 10, 0 ,0)
    assert alert["engine_score"] == pytest.approx(1/15)
    alert = result[1]
    assert alert["alert_id"] == "A002"
    assert alert["account_id"] == "ST001"
    assert alert["rule_fired"] == "velocity"
    assert alert["amount"] == 600.0
    assert alert["timestamp"] == datetime(2026, 8, 8, 10, 11 ,0)

def test_build_input_window_edge():
    rows = [
                {"transaction_id": "T001", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 0, 0), "amount": 100.0},
                {"transaction_id": "T002", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 1, 0), "amount": 200.0},
                {"transaction_id": "T003", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 2, 0), "amount": 200.0},
                {"transaction_id": "T004", "account_id": "ST001", "counterparty_id": "ST004", "timestamp": datetime(2026, 8, 8, 10, 3, 0), "amount": 300.0},
                {"transaction_id": "T005", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 4, 0), "amount": 100.0},
                {"transaction_id": "T006", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 10, 0), "amount": 100.0},
                {"transaction_id": "T007", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 11, 0), "amount": 50.0},
                {"transaction_id": "T008", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 14, 0), "amount": 150.0},
                {"transaction_id": "T009", "account_id": "ST001", "counterparty_id": "ST004", "timestamp": datetime(2026, 8, 8, 10, 16, 0), "amount": 100.0},
                {"transaction_id": "T010", "account_id": "ST001", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 17, 0), "amount": 200.0},
                {"transaction_id": "T011", "account_id": "ST001", "counterparty_id": "ST002", "timestamp": datetime(2026, 8, 8, 10, 19, 0), "amount": 100.0},
                {"transaction_id": "T012", "account_id": "ST002", "counterparty_id": "ST001", "timestamp": datetime(2026, 8, 8, 10, 5, 0), "amount": 500.0},
                {"transaction_id": "T013", "account_id": "ST002", "counterparty_id": "ST003", "timestamp": datetime(2026, 8, 8, 10, 6, 0), "amount": 500.0},
            ]

    starts = defaultdict(list)
    starts["ST001"] = [datetime(2026, 8, 8, 10, 0, 0), datetime(2026, 8, 8, 10, 11, 0)]
    result = build_input(rows, starts)
    assert len(result) == 2
    alert = result[0]
    assert alert["alert_id"] == "A001"
    assert alert["account_id"] == "ST001"
    assert alert["rule_fired"] == "velocity"
    assert alert["amount"] == 1000.0
    assert alert["timestamp"] == datetime(2026, 8, 8, 10, 0 ,0)
    assert alert["engine_score"] == pytest.approx(1/15)
    alert = result[1]
    assert alert["alert_id"] == "A002"
    assert alert["account_id"] == "ST001"
    assert alert["rule_fired"] == "velocity"
    assert alert["amount"] == 600.0
    assert alert["timestamp"] == datetime(2026, 8, 8, 10, 11 ,0)    

def test_build_input_multiple_accounts():
    rows = [
    {"transaction_id": "T101", "account_id": "ST001", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 10, 0, 0), "amount": 100.0},
    {"transaction_id": "T102", "account_id": "ST001", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 10, 1, 0), "amount": 100.0},
    {"transaction_id": "T103", "account_id": "ST001", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 10, 2, 0), "amount": 100.0},
    {"transaction_id": "T104", "account_id": "ST001", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 10, 3, 0), "amount": 100.0},
    {"transaction_id": "T105", "account_id": "ST001", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 10, 4, 0), "amount": 100.0},
    {"transaction_id": "T106", "account_id": "ST002", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 11, 0, 0), "amount": 300.0},
    {"transaction_id": "T107", "account_id": "ST002", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 11, 1, 0), "amount": 300.0},
    {"transaction_id": "T108", "account_id": "ST002", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 11, 2, 0), "amount": 300.0},
    {"transaction_id": "T109", "account_id": "ST002", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 11, 3, 0), "amount": 300.0},
    {"transaction_id": "T110", "account_id": "ST002", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 11, 4, 0), "amount": 300.0},
    {"transaction_id": "T111", "account_id": "ST002", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 11, 8, 0), "amount": 300.0},
]

    starts = defaultdict(list)
    starts["ST001"] = [datetime(2026, 8, 8, 10, 0, 0)]
    starts["ST002"] = [datetime(2026, 8, 8, 11, 0, 0)]    
    result = build_input(rows, starts)
    assert len(result) == 2
    alert = result[0]
    assert alert["alert_id"] == "A001"
    assert alert["account_id"] == "ST001"
    assert alert["rule_fired"] == "velocity"
    assert alert["amount"] == 500.0
    assert alert["timestamp"] == datetime(2026, 8, 8, 10, 0 ,0)
    assert alert["engine_score"] == 0
    alert = result[1]
    assert alert["alert_id"] == "A002"
    assert alert["account_id"] == "ST002"
    assert alert["rule_fired"] == "velocity"
    assert alert["amount"] == 1800.0
    assert alert["timestamp"] == datetime(2026, 8, 8, 11, 0 ,0)
    assert alert["engine_score"] == pytest.approx(1/15)

def test_build_input_no_bursts():
    rows = [
    {"transaction_id": "T201", "account_id": "ST003", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 10, 0, 0), "amount": 100.0},
    {"transaction_id": "T202", "account_id": "ST003", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 10, 30, 0), "amount": 100.0},
    {"transaction_id": "T203", "account_id": "ST003", "counterparty_id": "ST009", "timestamp": datetime(2026, 8, 8, 11, 0, 0), "amount": 100.0},
]

    # case 1: nothing in starts at all
    starts_empty = defaultdict(list)

    # case 2: an account that is present but has no bursts
    starts_no_bursts = defaultdict(list)
    starts_no_bursts["ST003"] = []

    assert build_input(rows, starts_empty) == []
    assert build_input(rows, starts_no_bursts) == []
