import random
import time
from datetime import datetime

users = ["admin", "user1", "test", "guest"]
ips = ["192.168.1.10", "10.0.0.5", "172.16.0.3"]

def generate_log():
    return {
        "@timestamp": datetime.utcnow().isoformat(),
        "username": random.choice(users),
        "ip": random.choice(ips),
        "event": random.choice(["login_success", "login_failed"]),
    }

while True:
    log = generate_log()
    print(log)
    time.sleep(1)