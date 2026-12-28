import csv
import json
from fraud_engine.send_input import send
from dotenv import load_dotenv
import sys
alerts = []
labels = []
risk = {}
with open("tests/data/alerts_20_labels.csv", "r") as file:
    lines = csv.DictReader(file)
    for line in lines:
        risk[line["alert_id"]] = line["my_label"]
with open("tests/data/alerts_20.json", "r") as file:
    alerts = json.load(file)
with open("tests/data/alerts_20_labels.csv", "r") as file:
    answers = csv.DictReader(file)
    for alert in answers:
        labels.append(alert)


def risk_from_reply(response):
    if response is None:
        return "failed"
    try:
        return json.loads(response)["risk"]
    except json.JSONDecodeError:
        if response == "unknown":
            return f"timeout"
        elif response == "Accepted":
            return f"accepted"
        else:
            return "random text"
    except KeyError:
        return "No risk field"

test_replies = [
    '{"risk": "high", "reason": "Large amount with a high engine score."}',
    '{"reason": "The AI step failed, so this alert was not triaged."}',
    None,
    "unknown",
    "Accepted",
    "hello",
]

def compare(alert, reply):
    accounts = {}
    accounts["alert_id"] = alert["alert_id"]
    accounts["label"] = risk_from_reply(reply)
    accounts["expected_label"] = risk[alert["alert_id"]]
    accounts["matched"] = (accounts["label"] == accounts["expected_label"])
    accounts["raw_reply"] = reply
    return accounts
columns = ["alert_id", "label", "expected_label", "matched", "raw_reply"]

load_dotenv()
if "--send" in sys.argv:
    with open("results_20_alerts.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader() 
        for alert in alerts:
            reply = send(alert)
            row = (compare(alert, reply))
            writer.writerow(row)
else:   
    print("Number of alerts to be sent: ", len(alerts))

print(compare(alerts[0], test_replies[0]))
print(compare(alerts[18], test_replies[4]))
