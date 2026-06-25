import time

def exponential_retry(attempt):

    wait_time = 2 ** attempt

    print(f"Retrying in {wait_time} seconds...")

    time.sleep(wait_time)