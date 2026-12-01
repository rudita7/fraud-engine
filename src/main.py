from fraud_engine.loader import loader
from fraud_engine.rules import flag
def main():
    transactions = loader("transactions.csv") #list of dicts
    transactions = [(t["account_id"], t["timestamp"]) for t in transactions]
    flagged = flag(transactions)  #created a tuple of account_id and timestamp for each transaction and passed it to the flag function to get the flagged accounts
    print(flagged)


if __name__ == "__main__":
    main()