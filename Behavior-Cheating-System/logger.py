import csv
from datetime import datetime
import os

FILE = "behavior_log.csv"

def log_behavior(typing, focus, answer_changes, trust):
    file_exists = os.path.isfile(FILE)

    with open(FILE, mode="a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow(["timestamp", "typing", "focus", "answer_changes", "trust_score"])

        writer.writerow([
            datetime.now(),
            typing,
            focus,
            answer_changes,
            trust
        ])
