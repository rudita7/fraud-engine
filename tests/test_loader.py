import pytest
from datetime import datetime
from fraud_engine.loader import loader
def test_missing_header(tmp_path):
    f = tmp_path / "sample.csv"
    f.write_text("transaction_id,account_id,counterparty_id,timestamp\n"
                "T1,A,B,2026-03-04T10:00:00\n"
                "T2,A,C,2026-03-04T10:05:00\n"
                "T3,B,A,2026-03-04T10:07:00\n")
    with pytest.raises(ValueError, match="line 1"):
        loader(f)
def test_missing_value(tmp_path):
    f = tmp_path / "sample.csv"
    f.write_text("transaction_id,account_id,counterparty_id,timestamp,amount\n"
                 "T1,A,B,2026-03-04T10:00:00,125.50\n"
                 "T2,A,C,2026-03-04T10:05:00\n"
                 "T3,B,A,2026-03-04T10:07:00,980.25\n"
    )
    with pytest.raises(ValueError, match="line 3"):
        loader(f)
def test_bad_timestamp(tmp_path):
    f = tmp_path / "sample.csv"
    f.write_text("transaction_id,account_id,counterparty_id,timestamp,amount\n"
        "T1,A,B,2026-03-04T10:00:00,125.50\n"
        "T2,A,C,2026-03-04T10:05:00,40.00\n"
        "T3,B,A,2026-03-04T40:07:00,980.25\n"
    )
    with pytest.raises(ValueError, match="line 4"):
        loader(f)

    f.write_text("transaction_id,account_id,counterparty_id,timestamp,amount\n"
        "T1,A,B,2026-03-04T10:00:00,125.50\n"
        "T2,A,C,yesterday,40.00\n"
        "T3,B,A,2026-03-04T10:07:00,980.25\n"
    )
    with pytest.raises(ValueError, match="line 3"):
        loader(f)

def test_bad_amount(tmp_path):
    f = tmp_path / "sample.csv"
    f.write_text("transaction_id,account_id,counterparty_id,timestamp,amount\n"
                "T1,A,B,2026-03-04T10:00:00,abd\n"
                "T2,A,C,2026-03-04T10:05:00,40.00\n"
                "T3,B,A,2026-03-04T10:07:00,980.25\n"
    )
    with pytest.raises(ValueError, match = "line 2"):
        loader(f)

def test_valid_amount(tmp_path):
    f = tmp_path / "sample.csv"
    f.write_text("transaction_id,account_id,counterparty_id,timestamp,amount\n"
        "T1,A,B,2026-03-04T10:00:00,125.50\n"
        "T2,A,C,2026-03-04T10:05:00,-40.00\n"
        "T3,B,A,2026-03-04T10:07:00,980.25\n"

    )
    assert loader(f) == [
    {"transaction_id": "T1", "account_id": "A", "counterparty_id": "B",
     "timestamp": datetime(2026, 3, 4, 10, 0, 0), "amount": 125.5},
    {"transaction_id": "T2", "account_id": "A", "counterparty_id": "C",
     "timestamp": datetime(2026, 3, 4, 10, 5, 0), "amount": -40.0},
    {"transaction_id": "T3", "account_id": "B", "counterparty_id": "A",
     "timestamp": datetime(2026, 3, 4, 10, 7, 0), "amount": 980.25},
]

def test_valid_rows(tmp_path):
    f = tmp_path / "sample.csv"
    f.write_text("transaction_id,account_id,counterparty_id,timestamp,amount\n"
        "T1,A,B,2026-03-04T10:00:00,125.50\n"
        "T2,A,C,2026-03-04T10:05:00,40.00\n"
        "T3,B,A,2026-03-04T10:07:00,980.25\n"
    )
    assert loader(f) == [
   {"transaction_id": "T1", "account_id": "A", "counterparty_id": "B",
        "timestamp": datetime(2026, 3, 4, 10, 0, 0), "amount": 125.5},
    {"transaction_id": "T2", "account_id": "A", "counterparty_id": "C",
        "timestamp": datetime(2026, 3, 4, 10, 5, 0), "amount": 40.0},
    {"transaction_id": "T3", "account_id": "B", "counterparty_id": "A",
    "timestamp": datetime(2026, 3, 4, 10, 7, 0), "amount": 980.25},    
    ]

def test_middle_missing_value(tmp_path):
    f = tmp_path / "sample.csv"
    f.write_text("transaction_id,account_id,counterparty_id,timestamp,amount\n"
        "T1,A,B,,125.50\n"
        "T2,A,C,2026-03-04T10:05:00,40.00\n"
        "T3,B,A,2026-03-04T10:07:00,980.25\n"
    )
    with pytest.raises(ValueError, match = "line 2"):
        loader(f)

def test_missing_rows(tmp_path):
    f = tmp_path / "sample.csv"
    f.write_text(
        "transaction_id,account_id,counterparty_id,timestamp,amount\n"
    )
    assert loader(f) == []
