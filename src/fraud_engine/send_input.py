
import requests
import json
import os
import time
max_attempt = 3
def send(alert):
    body = json.dumps(alert, default=str)
    for attempt in range(3):
        try:
            response = requests.post(url= os.environ["MAKE_WEBHOOK_URL"], data=body, headers={"Content-Type": "application/json"}, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.ConnectionError:
            print("error type: Connection Error, attempt", attempt + 1)
            if attempt < max_attempt - 1:
                time.sleep(10)
        except requests.exceptions.Timeout:
            return f"unknown"
        except requests.RequestException as e:
            print("error type: ", type(e).__name__)
            return None
    return None
    


