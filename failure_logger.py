import json
import os
from datetime import datetime

LOG_FILE = "failed_logs.json"

def log_failure(event, attempts, reason):
    data = {
        "event": event,
        "attempts": attempts,
        "status": "failed",
        "reason": reason,
        "timestamp": str(datetime.now()),
        "logged": True
    }

    # Load existing logs if the file exists
    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r") as file:
                logs = json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            logs = []
    else:
        logs = []

    # Add the new log entry
    logs.append(data)

    # Save all logs back as a valid JSON array
    with open(LOG_FILE, "w") as file:
        json.dump(logs, file, indent=4)

    return data 