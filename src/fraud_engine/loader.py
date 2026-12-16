from datetime import datetime, timedelta
import csv
""""
Loader function reads and loads information from a csv file of transactions. For every row, it checks for invalid data types and missing values and raises ValueError accordingly
with specific error messages pointing the user to the specific missing value and line. 
It also converts each string to its appropriate data type where necessary for a given column.
If all checks are passed, it returns the updated list of information in the form of a list.

"""

def loader(filename: str) -> list[dict]: 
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

            


