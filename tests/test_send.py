import pytest
import requests
from datetime import datetime
from fraud_engine.send_input import send

class FakeResponse:
    def __init__(self, text="ok", status=200):
        self.text = text
        self.status = status
    def raise_for_status(self):
        if self.status >= 400:
            raise requests.HTTPError("fake error")
def test_good_status(monkeypatch):
    alert = {
        "alert_id": "A001",
        "account_id": "ST001",
        "rule_fired": "velocity",
        "timestamp": datetime(2026, 8, 8, 10, 0, 0),
        "amount": 1000.0,
        "engine_score": 1 / 15,
    }
    monkeypatch.setenv("MAKE_WEBHOOK_URL", "http://fake.invalid")
    def fake_post(*args, **kwargs):
        return FakeResponse() #create the fakeresponse object first similar to how requests.post creates a response object
    monkeypatch.setattr("requests.post", fake_post)
    result = send(alert)
    assert result == FakeResponse().text #only call the .text here for comparison since we expect the call to be a success so it should return a response.text

def test_error_status_case(monkeypatch):
    alert = {
        "alert_id": "A001",
        "account_id": "ST001",
        "rule_fired": "velocity",
        "timestamp": datetime(2026, 8, 8, 10, 0, 0),
        "amount": 1000.0,
        "engine_score": 1 / 15,
        }
    monkeypatch.setenv("MAKE_WEBHOOK_URL", "http://fake.invalid")
    def fake_post(*args, **kwargs):  #acts as the fake server so it needs to behave differently for every test
        return FakeResponse(status=404)
    monkeypatch.setattr("requests.post", fake_post)
    result = send(alert)
    assert result == None

def test_connection_error(monkeypatch):
    alert = {
            "alert_id": "A001",
            "account_id": "ST001",
            "rule_fired": "velocity",
            "timestamp": datetime(2026, 8, 8, 10, 0, 0),
            "amount": 1000.0,
            "engine_score": 1 / 15,
            }
    monkeypatch.setenv("MAKE_WEBHOOK_URL", "http://fake.invalid")
    def fake_post(*args, **kwargs):
        raise requests.ConnectionError()
    monkeypatch.setattr("requests.post", fake_post)
    def fake_sleep(*args):
        pass
    monkeypatch.setattr("time.sleep", fake_sleep)
    result = send(alert)
    assert result == None

def test_timeout_error(monkeypatch):
    alert = {
                    "alert_id": "A001",
                    "account_id": "ST001",
                    "rule_fired": "velocity",
                    "timestamp": datetime(2026, 8, 8, 10, 0, 0),
                    "amount": 1000.0,
                    "engine_score": 1 / 15,
    }
    monkeypatch.setenv("MAKE_WEBHOOK_URL", "http://fake.invalid")
    def fake_post(*args, **kwargs):
        raise requests.exceptions.Timeout
    monkeypatch.setattr("requests.post", fake_post)
    result = send(alert)
    assert result == "unknown"