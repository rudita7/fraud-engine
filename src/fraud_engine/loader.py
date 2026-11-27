from datetime import datetime, timedelta
import csv

def loader(filename):
    with open(filename, "r") as file1:
        lines = csv.DictReader(file1)
        if lines.fieldnames != ["transaction_id","account_id","counterparty_id","timestamp","amount"]:
            raise ValueError("missing column from line 1")
        lines = list(lines)
        output = []
        for i in range(len(lines)):
            for k, v in lines[i].items():
                if v == "" or v == None:
                    key = k
                    raise ValueError(f"missing {key} from line {i+2}")
            try:
                lines[i]["timestamp"] = datetime.fromisoformat(lines[i]["timestamp"])
            except ValueError:
                raise ValueError(f"bad timestamp at line {i + 2}")
            try:
                lines[i]["amount"] = float(lines[i]["amount"])
            except ValueError:
                raise ValueError(f"bad amount at line {i + 2}")
            output.append(lines[i])

        return output

            


