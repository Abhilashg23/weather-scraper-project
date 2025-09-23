import schedule
import time
from main import get_weather, run_cli

def job(city="Bengaluru"):
    print("Fetching weather...")
    run_cli(city)

def start_scheduler(city="Bengaluru"):
    schedule.every(1).hours.do(job, city=city)
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    start_scheduler("Bengaluru")
