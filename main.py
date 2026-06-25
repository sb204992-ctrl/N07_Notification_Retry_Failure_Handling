import random

from retry_handler import exponential_retry

from failure_logger import log_failure

def send_notification():

    event = "email_send"

    max_attempts = 3

    for attempt in range(1,max_attempts + 1):

        success = random.choice([True, False])

        if success:
            return {
        "event": event,
        "attempts": attempt,
        "status": "success"
    }
        
        else:

            if attempt < max_attempts:

                exponential_retry(attempt)

            else:

                return log_failure(
                    event,
                    attempt,
                    "bounce"
                )
            
result = send_notification()

print(result)

        