from fraud_engine.loader import loader
from fraud_engine.rules import flag, score, time_gen, risk_gen
from fraud_engine.generate import generate
from fraud_engine.writer import writer
from fraud_engine.reportbuild import builder, reportwriter
from fraud_engine.input import build_input
import json
from fraud_engine.send_input import send
from dotenv import load_dotenv
import sys
def main():
    load_dotenv()
    rows, answer_key = generate()
    writer(rows, "transactions.csv")
    transactions = loader("transactions.csv") #list of dicts
    rows = transactions
    transactions = [(t["account_id"], t["timestamp"]) for t in transactions]
    flagged = flag(transactions)  #created a tuple of account_id and timestamp for each transaction and passed it to the flag function to get the flagged accounts
    output = score(transactions)
    answer = risk_gen(output)
    timestamps = time_gen(transactions)
    alerts = build_input(rows, timestamps)
    print(alerts)
    print(len(alerts))
    print(json.dumps(alerts[0], default=str))
    information = builder(output, answer, timestamps, loader("transactions.csv"))
    reportwriter(information)
    failed = 0
    success = 0
    unknown = 0
    if "--send" in sys.argv:
        for alert in alerts:
            result = send(alert)
            if result is None:
                failed += 1
                print("The connection request has failed", alert["alert_id"])
            elif result == "unknown":
                unknown += 1
                print("Unknown (timeout): check whether this arrived", alert["alert_id"])
            else:
                success += 1
        print("Success: ", success,"Failure: ",failed, "Unknown", unknown)
    else:
         print("not sending alerts to triage")


if __name__ == "__main__":

    main()