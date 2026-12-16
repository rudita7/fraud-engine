from collections import defaultdict
import csv
def builder(score, risk_gen, time_gen, transactions):
    information = defaultdict(list)
    amounts = defaultdict(int)
    for transaction in transactions:
        amounts[transaction["account_id"]] += transaction["amount"]
    for account in risk_gen:
            information[account].append(score[account])
            information[account].append(time_gen[account])
            information[account].append(amounts[account])
    return information

        
def reportwriter(information, filename="report.csv"):
    columns = ["account_id", "bursts", "timestamps", "total_amount"]
    with open(filename, "w") as file1:
        writer = csv.DictWriter(file1, fieldnames=columns)
        writer.writeheader()
        for account, (bursts, timestamps, total_amount) in information.items():
            row = {
                 "account_id": account,
                 "bursts": bursts,
                 "timestamps": ";".join(t.isoformat() for t in timestamps),
                 "total_amount": round(total_amount, 2)
            }
            writer.writerow(row)
         