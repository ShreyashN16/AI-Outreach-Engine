import csv
import os
from datetime import datetime

LOG_FILE = "logs/sent_log.csv"


def already_sent(email):

    if not os.path.exists(LOG_FILE):
        return False

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) > 1 and row[1] == email:
                return True

    return False


def log_email(company, email, sector):

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            company,
            email,
            sector,
            datetime.now().isoformat()
        ])