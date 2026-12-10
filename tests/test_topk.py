from datetime import datetime
from fraud_engine.rules import score
def test_score_invalid_frame():
    failed_frame = [
    ("ST001", datetime(2026, 8, 8, 10, 0)),    # minute 0
    ("ST001", datetime(2026, 8, 8, 10, 9)),    # minute 9
    ("ST001", datetime(2026, 8, 8, 10, 10)),   # minute 10
    ("ST001", datetime(2026, 8, 8, 10, 11)),   # minute 11
    ("ST001", datetime(2026, 8, 8, 10, 12)),   # minute 12
    ("ST001", datetime(2026, 8, 8, 10, 13)),
    ]
    assert score(failed_frame,n=5, w=10) == {"ST001":1}

def test_score_valid_frame():
    valid_frame = [
    ("ST001", datetime(2026, 8, 8, 10, 0)),    # minute 0
    ("ST001", datetime(2026, 8, 8, 10, 5)),    # minute 9
    ("ST001", datetime(2026, 8, 8, 10, 6)),   # minute 10
    ("ST001", datetime(2026, 8, 8, 10, 8)),   # minute 11
    ("ST001", datetime(2026, 8, 8, 10, 9)),   # minute 12
    ("ST001", datetime(2026, 8, 8, 10, 12))
    ]
    assert score(valid_frame,n=5, w=10) == {"ST001":1}
    valid_frame = [
    ("ST001", datetime(2026, 8, 8, 10, 0)),    # minute 0
    ("ST001", datetime(2026, 8, 8, 10, 5)),    # minute 9
    ("ST001", datetime(2026, 8, 8, 10, 6)),   # minute 10
    ("ST001", datetime(2026, 8, 8, 10, 8)),   # minute 11
    ("ST001", datetime(2026, 8, 8, 10, 9)),   # minute 12
    ("ST001", datetime(2026, 8, 8, 10, 12)),
    ("ST001", datetime(2026, 8, 8, 10, 14)),
    ("ST001", datetime(2026, 8, 8, 10, 17)),
    ("ST001", datetime(2026, 8, 8, 10, 18)),
    ("ST001", datetime(2026, 8, 8, 10, 20)),
    ]
    assert score(valid_frame,n=5, w=10) == {"ST001":2}

def test_score_boundary():
    transactions = [
        ("ST001", datetime(2026, 8, 8, 10, 0)),    # minute 0
        ("ST001", datetime(2026, 8, 8, 10, 5)),    # minute 9
        ("ST001", datetime(2026, 8, 8, 10, 6)),   # minute 10
        ("ST001", datetime(2026, 8, 8, 10, 8)),   # minute 11
        ("ST001", datetime(2026, 8, 8, 10, 10)),
    ]
    assert score(transactions,n=5, w=10) == {"ST001":1}

def test_score_skip():
    transactions = [
            ("ST001", datetime(2026, 8, 8, 10, 2)),    # minute 0
            ("ST001", datetime(2026, 8, 8, 10, 5)),    # minute 9
            ("ST001", datetime(2026, 8, 8, 10, 6)),   # minute 10
            ("ST001", datetime(2026, 8, 8, 10, 8)),   # minute 11
            ("ST001", datetime(2026, 8, 8, 10, 10)),
            ("ST001", datetime(2026, 8, 8, 10, 12)),
            ("ST001", datetime(2026, 8, 8, 10, 14)),
            ("ST001", datetime(2026, 8, 8, 10, 17)),
            ("ST001", datetime(2026, 8, 8, 10, 18)),
            ("ST001", datetime(2026, 8, 8, 10, 20)),
    ]
    assert score(transactions,n=5, w=10) == {"ST001":1}

def test_score_less_than_N(n=5, w=10):
    transactions = [
        ("ST001", datetime(2026, 8, 8, 10, 2)),    # minute 0
        ("ST001", datetime(2026, 8, 8, 10, 5)),    # minute 9
        ("ST001", datetime(2026, 8, 8, 10, 6)),   # minute 10
        ("ST001", datetime(2026, 8, 8, 10, 8)),
    ]
    assert score(transactions,n=5, w=10) == {"ST001":0}
def test_score_sorted():
    transactions = [
        ("ST001", datetime(2026, 8, 8, 10, 5)),    # minute 0
        ("ST001", datetime(2026, 8, 8, 10, 2)),    # minute 9
        ("ST001", datetime(2026, 8, 8, 10, 8)),   # minute 10
        ("ST001", datetime(2026, 8, 8, 10, 6)),   # minute 11
        ("ST001", datetime(2026, 8, 8, 10, 10))
    ]
    assert score(transactions,n=5, w=10) == {"ST001":1}

def test_score_varied():
    transactions = [
        ("ST001", datetime(2026, 8, 8, 10, 2)),    # minute 0
        ("ST001", datetime(2026, 8, 8, 10, 5)),    # minute 9
        ("ST001", datetime(2026, 8, 8, 10, 6)),   # minute 10
        ("ST001", datetime(2026, 8, 8, 10, 8)),   # minute 11
        ("ST001", datetime(2026, 8, 8, 10, 10))
    ]
    assert score(transactions, n=3, w=10) == {"ST001":1}
def test_score_several_acc():
    transactions = [
        ("ST001", datetime(2026, 8, 8, 10, 2)),    # minute 0
        ("ST001", datetime(2026, 8, 8, 10, 5)),    # minute 9
        ("ST001", datetime(2026, 8, 8, 10, 6)),   # minute 10
        ("ST001", datetime(2026, 8, 8, 10, 8)),   # minute 11
        ("ST002", datetime(2026, 8, 8, 10, 10)),
        ("ST001", datetime(2026, 8, 8, 10, 11))
    ]
    assert score(transactions,n=5,w=10) == {"ST001":1, "ST002":0}

def test_no_input():
    transactions = []
    assert score(transactions, n=5, w=10) == {}



