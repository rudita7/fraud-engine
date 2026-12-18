
from datetime import datetime, timedelta
"""
Builds the alert dictionaries from fraud_engine that the AI triage receives as input  
to calculate the risk and determine the reason for each alert.
"""
def build_input(transactions, timestamps, rule_fired="velocity", w=10):
    counter = 1
    results = []
    for account in timestamps:
        for i, start in enumerate(timestamps[account]):
            answer = {}
            answer["alert_id"] = f"A{counter:03d}"
            answer["account_id"] = account
            answer["rule_fired"] = rule_fired
            answer["timestamp"] = start
            right_edge = start + timedelta(minutes=w)
            count = 0
            total = 0
            for transaction in transactions:
                if transaction["account_id"] == account and  start <= transaction["timestamp"] <= right_edge:
                    count += 1
                    total += transaction["amount"]
            amount = round(total, 2)
            engine_score = (count - 5)/(20-5)
            answer["amount"] = amount
            answer["engine_score"] = engine_score
            counter += 1
            results.append(answer)
    return results

