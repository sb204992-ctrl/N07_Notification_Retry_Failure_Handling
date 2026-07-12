import json
import os

from failure_logger import log_failure

LOG_FILE = "failed_logs.json"


def test_log_failure_writes_valid_json():
    # Start with a clean log file
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)

    # Write three failure records
    log_failure("email_send", 1, "bounce")
    log_failure("sms_send", 2, "timeout")
    log_failure("push_send", 3, "network")

    # Read them back
    with open(LOG_FILE, "r") as file:
        logs = json.load(file)

    assert len(logs) == 3
    assert logs[0]["event"] == "email_send"
    assert logs[1]["event"] == "sms_send"
    assert logs[2]["event"] == "push_send" 