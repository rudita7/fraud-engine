import csv

def writer(rows, filename="transactions.csv"):
    columns = ["transaction_id", "account_id", "counterparty_id", "timestamp", "amount"]
    with open(filename, "w") as file1:
        writer = csv.DictWriter(file1, fieldnames = columns)
        writer.writeheader()
        writer.writerows(rows)
        
