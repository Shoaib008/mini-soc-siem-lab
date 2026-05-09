from elasticsearch import Elasticsearch
from collections import defaultdict
import time

es = Elasticsearch("http://localhost:9200")

failed_logins = defaultdict(int)

print("SOC DETECTION ENGINE STARTED")

while True:
    res = es.search(index="soc-logs")

    for hit in res["hits"]["hits"]:
        log = hit["_source"]

        ip = log.get("ip")
        event = log.get("event")

        if event == "login_failed":
            failed_logins[ip] += 1

            if failed_logins[ip] >= 5:
                print("🚨 BRUTE FORCE ALERT:", ip)

    time.sleep(5)