from fraud_engine.generate import generate
from fraud_engine.loader import loader
from fraud_engine.rules import flag
from fraud_engine.rules import score
from fraud_engine.rules import risk_gen
from fraud_engine.rules import time_gen
from fraud_engine.reportbuild import builder
from fraud_engine.reportbuild import reportwriter
import csv
import time
import statistics
def make_big(filename="big_transactions.csv"):
    columns = ["transaction_id", "account_id", "counterparty_id", "timestamp", "amount"]
    rows, answer_key = generate(seed=42, w=10, readings_per_account=100, n=5, num_accounts=1000, num_frauds=3)
    with open(filename, "w", newline="") as file1:
        writer = csv.DictWriter(file1, fieldnames= columns)
        writer.writeheader()
        writer.writerows(rows)
def time_1():
    start = time.perf_counter()
    transactions = loader("big_transactions.csv") #list of dicts
    rows = transactions
    transactions = [(t["account_id"], t["timestamp"]) for t in transactions]
    flagged = flag(transactions)  #created a tuple of account_id and timestamp for each transaction and passed it to the flag function to get the flagged accounts
    output = score(transactions)
    answer = risk_gen(output)
    timestamps = time_gen(transactions)
    information = builder(output, answer, timestamps, rows)
    elapsed = time.perf_counter() - start
    return elapsed
if __name__ == "__main__":
    results = []
    for i in range(10):
        results.append(time_1())
    print(results)
    print(statistics.median(results))
    print(min(results))
    print(max(results))

    make_big()
    