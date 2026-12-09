
import json
import random
from datetime import date, timedelta
from pathlib import Path

USERNAME = "wnqqnw19"
START_DATE = date(2015, 4, 5)
END_DATE = date(2024, 5, 13)

WEEKDAY_ACTIVITY = 0.80
WEEKEND_ACTIVITY = 0.30
MAX_CONTRIBUTIONS = 10

random.seed(42)

records = []
current = START_DATE

while current <= END_DATE:
    probability = (
        WEEKDAY_ACTIVITY
        if current.weekday() < 5
        else WEEKEND_ACTIVITY
    )

    count = (
        random.randint(1, MAX_CONTRIBUTIONS)
        if random.random() < probability
        else 0
    )

    records.append({
        "date": current.isoformat(),
        "count": count
    })

    current += timedelta(days=1)

dataset = {
    "username": USERNAME,
    "synthetic": True,
    "start_date": START_DATE.isoformat(),
    "end_date": END_DATE.isoformat(),
    "contributions": records
}

Path("contributions.json").write_text(
    json.dumps(dataset, indent=2),
    encoding="utf-8"
)

Path("README.md").write_text(
    "# Contribution Demo\n\n"
    "Synthetic contribution history for testing "
    "and visualization.\n\n"
    f"Period: {START_DATE} to {END_DATE}\n\n"
    "This dataset does not represent actual "
    "historical development activity.\n",
    encoding="utf-8"
)

print("Generation completed.")
print("Username:", USERNAME)
print("Total days:", len(records))
print("Active days:", sum(r["count"] > 0 for r in records))
print("Simulated commits:", sum(r["count"] for r in records))
