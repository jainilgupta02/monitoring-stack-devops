import re

LOG_FILE = "app.log"

def analyze_logs():
    errors = 0
    warnings = 0

    with open(LOG_FILE) as f:
        for line in f:
            if "ERROR" in line:
                errors += 1
            elif "WARN" in line:
                warnings += 1

    print("📊 Log Analysis Report")
    print("----------------------")
    print(f"Errors   : {errors}")
    print(f"Warnings : {warnings}")

if __name__ == "__main__":
    analyze_logs()
