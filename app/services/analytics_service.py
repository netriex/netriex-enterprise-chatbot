import json
import os
from datetime import datetime

ANALYTICS_FILE = "data/analytics/events.json"
os.makedirs("data/analytics", exist_ok=True)

def log_event(event_type: str, payload: dict):
    event = {
        "event_type": event_type,
        "payload": payload,
        "timestamp": datetime.utcnow().isoformat()
    }

    with open(ANALYTICS_FILE, "a") as f:
        f.write(json.dumps(event) + "\n")
