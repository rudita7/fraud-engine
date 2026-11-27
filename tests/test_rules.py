import pytest
from datetime import datetime
from fraud_engine.rules import flag


def test_two_transactions_in_one_window():
    transactions = [
        ("A", datetime(2026, 3, 4, 10, 0)),
        ("A", datetime(2026, 3, 4, 10, 5))
    ]
    assert flag(transactions, n=3, w=10) == set()
def test_three_transactions_in_one_window():
    transaction = [
          ("A", datetime(2026, 3, 4, 10, 0)),
          ("A", datetime(2026, 3, 4, 10, 5)), 
          ("A", datetime(2026, 3, 4, 10, 10))
    ]
    assert flag(transaction, n=3, w=10) == {"A"}

def test_three_transaction_outside_window():
    transaction = [
        ("A", datetime(2026, 3, 4, 10, 0)),
        ("A", datetime(2026, 3, 4, 10, 5)), 
        ("A", datetime(2026, 3, 4, 10, 11))
    ]
    assert flag(transaction, n=3, w=10) == set()

def test_zero_transaction_in_window():
    transaction = []
    assert flag(transaction, n=3, w=10) == set()
def test_three_transactions_from_different_accounts():
    transaction = [
            ("A", datetime(2026, 3, 4, 10, 0)),
            ("B", datetime(2026, 3, 4, 10, 5)), 
            ("A", datetime(2026, 3, 4, 10, 10))
        ]
    assert flag(transaction, n=3, w=10) == set()
def test_transactions_out_of_order():
    transaction = [
        ("A", datetime(2026, 3, 4, 10, 0)),
        ("B", datetime(2026, 3, 4, 10, 7)), 
        ("A", datetime(2026, 3, 4, 10, 5))
    ]
    assert flag(transaction, n=3, w=10) == set()

def test_three_transactions_out_of_order():
    transaction = [
            ("A", datetime(2026, 3, 4, 10, 0)),
            ("B", datetime(2026, 3, 4, 10, 7)), 
            ("A", datetime(2026, 3, 4, 10, 5)),
            ("A", datetime(2026, 3, 4, 10, 4))
        ]
    assert flag(transaction, n=3, w=10) == {"A"} 

def test_three_transaction_from_different_accounts():
    transaction = [
                ("A", datetime(2026, 3, 4, 10, 0)),
                ("B", datetime(2026, 3, 4, 10, 5)),
                ("A", datetime(2026, 3, 4, 10, 7)),
                ("A", datetime(2026, 3, 4, 10, 10))
            ]
    assert flag(transaction, n=3, w=10) == {"A"}
 