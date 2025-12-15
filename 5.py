import schedule
import time
from datetime import datetime

def print_ku():
    current_hour = datetime.now().hour
    ku_count = ((current_hour - 1) % 12) + 1
    print("Ку" * ku_count)

schedule.every().hour.at(":00").do(print_ku)

print("Планировщик запущен.")

while True:
    schedule.run_pending()
    time.sleep(1)

