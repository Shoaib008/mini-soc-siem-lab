import requests
import json
import time
from datetime import datetime

url = "http://localhost:9200/soc-logs/_doc"

def generate_log():
    return {
        "@timestamp": datetime.utcnow().isoformat(),
        "username": "admin",
        "ip": "192.168.1.10",
        "event": "login_failed",
        "status_code": 401
    }

print("STARTING SOC PIPELINE")

while True:
    log = generate_log()

    response = requests.post(
        url,
        headers={"Content-Type": "application/json"},
        data=json.dumps(log)
    )

    print(response.status_code, response.text)

    time.sleep(2)