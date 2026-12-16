import pytest
from datetime import datetime
from fraud_engine.reportbuild import reportwriter
import csv
def test_reportwriter(tmp_path):
    path = tmp_path / "report.csv"
    information = {
    "ST001": [2, [datetime(2026, 8, 8, 10, 0), datetime(2026, 8, 8, 10, 40)], 1520.75],
    "ST002": [1, [datetime(2026, 8, 8, 11, 5)], 310.5],
    "ST003": [0, [], 87.0], 
    }
    reportwriter(information, str(path))
    with open(path, "r") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 3
    assert rows[0] == {"account_id": "ST001", "bursts": "2",
    "timestamps": "2026-08-08T10:00:00;2026-08-08T10:40:00", "total_amount": "1520.75"}
    assert rows[1] == {"account_id": "ST002", "bursts": "1",
    "timestamps": "2026-08-08T11:05:00", "total_amount": "310.5"}
    assert rows[2] == {"account_id":"ST003", "bursts":"0", "timestamps":"", "total_amount":"87.0"}
