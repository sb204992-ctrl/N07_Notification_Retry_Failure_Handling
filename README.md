Notification Retry & Failure Handling

Objective

The objective of this project is to ensure notifications are not lost when temporary failures occur. The system automatically retries failed notifications using exponential backoff and logs failed attempts for tracking and debugging.

Features

- Notification sending simulation
- Exponential backoff retry mechanism
- Maximum retry limit
- Failure logging
- Timestamp recording
- JSON-based log storage

Technologies Used

- Python 3
- JSON
- VS Code

Project Structure

N07_Notification_Retry_Failure_Handling/

- main.py
- retry_handler.py
- failure_logger.py
- failed_logs.json
- README.md

How It Works

1. A notification is sent.
2. If sending succeeds, the process ends.
3. If sending fails, the system retries using exponential backoff.
4. The retry delay increases after each failure.
5. After the maximum number of attempts is reached, the failure is logged.
6. Failure details are stored in failed_logs.json.

How To Run

Open the project folder in VS Code.

Run the following command:

python main.py

Retry Logic

The retry mechanism is implemented in retry_handler.py using exponential backoff.

Formula:
wait_time = 2 ** attempt

The waiting time increases after every failed attempt before retrying the notification.

Example:
Attempt 1 → Wait 2 seconds
Attempt 2 → Wait 4 seconds
Attempt 3 → Wait 8 seconds

If all retry attempts fail, the notification details are stored in failed_logs.json.



Sample Success Output

{
  "event": "email_send",
  "attempts": 1,
  "status": "success"
}

Sample Failure Output

{
  "event": "email_send",
  "attempts": 3,
  "status": "failed",
  "reason": "bounce",
  "logged": true
}

Conclusion

This project demonstrates a Notification Retry and Failure Handling system using Python.It retries failed notifications using exponential backoff and logs permanent failures into a JSON file.