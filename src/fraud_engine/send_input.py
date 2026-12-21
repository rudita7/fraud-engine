
import requests
import json
import os
def send(alert):
    body = json.dumps(alert, default=str)
    try:
        response = requests.post(url= os.environ["MAKE_WEBHOOK_URL"], data=body, headers={"Content-Type": "application/json"}, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print("error type: ", type(e).__name__)  #only sending the error type and not the url as well for security
        return None
    return response.text




