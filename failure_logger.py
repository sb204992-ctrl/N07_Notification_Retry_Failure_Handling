import json

from datetime import datetime

def log_failure(event, attempts, reason):

    data = {
        "event": event,
        "attempts": attempts,
        "status": "failed",
        "reason": reason,
        "timestamp": str(datetime.now()),
        "logged": True
    }

    with open("failed_logs.json", "a") as file:

        json.dump(data, file)

        file.write("\n")

    return data