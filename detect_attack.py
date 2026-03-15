from collections import defaultdict
from datetime import datetime
import re


# ----

LOG_FILE = "web_activity.log"


def extract_user_id(line: str):
    match = re.search(r'authorizedUserId:\s*"([^"]+)"', line)
    return match.group(1) if match else None

def extract_timestamp(line: str):
    parts = line.strip().split()
    if not parts:
        return None
    try:
        return datetime.fromisoformat(parts[0].replace("Z", "+00:00"))
    except ValueError:
        return None

def main():
    user_requests = defaultdict(list)

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            for line in f:
                if "/api/factory/machine/status" not in line:
                    continue

                user_id = extract_user_id(line)
                timestamp = extract_timestamp(line)

                if user_id and timestamp:
                    user_requests[user_id].append(timestamp)

    except FileNotFoundError:
        print(f"File not found: {LOG_FILE}")
        return

    if not user_requests:
        print("No suspicious API requests found.")
        return

    print("=== Suspicious Request Timing Analysis ===")
    found_any = False

    for user_id, timestamps in user_requests.items():
        timestamps.sort()

        if len(timestamps) < 3:
            continue

        intervals = []
        for i in range(1, len(timestamps)):
            diff = (timestamps[i] - timestamps[i - 1]).total_seconds()
            intervals.append(diff)

        if len(set(intervals)) == 1:
            found_any = True
            print(f"User ID: {user_id}")
            print(f"Requests: {len(timestamps)}")
            print(f"Fixed interval: {intervals[0]} seconds")
            print("-" * 40)

    if not found_any:
        print("No perfectly fixed-interval activity detected.")

if __name__ == "__main__":
    main()
