
import json
import os
from datetime import datetime

LOG_FILE = os.path.join(os.path.dirname(__file__), "../logs/detections_log.json")

def log_detection(text, phrase):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "phrase": phrase,
        "sample": text[:300] + "..." if len(text) > 300 else text
    }

    # Ensure logs folder exists
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

    # Create file if not exists
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, indent=4)

    # Append to log
    with open(LOG_FILE, "r+", encoding="utf-8") as f:
        data = json.load(f)
        data.append(entry)
        f.seek(0)
        json.dump(data, f, indent=4)
