from fraud_engine.loader import loader
from fraud_engine.rules import flag, score, time_gen, risk_gen
from fraud_engine.generate import generate
from fraud_engine.writer import writer
from fraud_engine.reportbuild import builder, reportwriter
from fraud_engine.input import build_input
def main():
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
    information = builder(output, answer, timestamps, loader("transactions.csv"))
    reportwriter(information)


if __name__ == "__main__":

    main()