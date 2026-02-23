# Log Analyzer & Brute Force Detection Tool
# Author: Shayan Naseer
# Description: Detects multiple failed login attempts from same IP

import re
from collections import defaultdict

LOG_FILE = "sample_logs.txt"
THRESHOLD = 3  # Number of failed attempts before alert

def detect_bruteforce():
    failed_attempts = defaultdict(int)

    with open(LOG_FILE, "r") as file:
        for line in file:
            if "Failed password" in line:
                # Extract IP address using regex
                match = re.search(r'from (\d+\.\d+\.\d+\.\d+)', line)
                if match:
                    ip = match.group(1)
                    failed_attempts[ip] += 1

    print("\n=== Brute Force Detection Report ===\n")

    for ip, count in failed_attempts.items():
        if count >= THRESHOLD:
            print(f"[ALERT] Suspicious activity detected from IP: {ip}")
            print(f"Failed Attempts: {count}\n")
        else:
            print(f"[INFO] IP {ip} had {count} failed attempt(s)")

if __name__ == "__main__":
    detect_bruteforce()