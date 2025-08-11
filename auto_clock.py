import schedule
import time
from datetime import datetime

def clock_in():
    print(f"[{datetime.now()}] Clocked in!")

def clock_out():
    print(f"[{datetime.now()}] Clocked out!")

# Schedule the tasks
schedule.every().day.at("07:00").do(clock_in)
schedule.every().day.at("17:00").do(clock_out)

print("Automation running...")

while True:
    schedule.run_pending()
    time.sleep(30)  # check every 30 seconds
