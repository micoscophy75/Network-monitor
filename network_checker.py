import os
import time
import datetime

# Website to check
host = "8.8.8.8"  # Google DNS

def check_connection():
    response = os.system(f"ping -c 1 {host} > /dev/null 2>&1")
    return response == 0

with open("network_log.txt", "a") as log:
    while True:
        if check_connection():
            status = "UP"
        else:
            status = "DOWN"
        
        log_entry = f"{datetime.datetime.now()} - Network is {status}\n"
        print(log_entry.strip())
        log.write(log_entry)
        log.flush()
        
        time.sleep(60)  # check every 60 seconds
