# monitor_display.py — Run this in a separate terminal to watch events live
import time
import os

LOG_FILE = "port_events.log"

def tail_log():
    print("=" * 60)
    print("  PORT STATUS MONITOR — Live View")
    print("=" * 60)
    print("Watching for port events...\n")

    seen = 0
    while True:
        try:
            with open(LOG_FILE, "r") as f:
                lines = f.readlines()
            new_lines = lines[seen:]
            for line in new_lines:
                seen += 1
                line = line.strip()
                if "ALERT" in line:
                    print(f"\033[91m{line}\033[0m")   # red for alerts
                elif "DOWN" in line:
                    print(f"\033[93m{line}\033[0m")   # yellow for down
                elif "UP" in line:
                    print(f"\033[92m{line}\033[0m")   # green for up
                else:
                    print(line)
        except FileNotFoundError:
            print("Waiting for log file...")
        time.sleep(1)

if __name__ == "__main__":
    tail_log()
