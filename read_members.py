import csv
import os
import sys

default_path = os.path.join(os.path.dirname(__file__), "mockaroo", "members.csv")
path = sys.argv[1] if len(sys.argv) > 1 else default_path

try:
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(row["first_name"], row["last_name"])
except FileNotFoundError:
    print(f"Error: file not found: {path}", file=sys.stderr)
    sys.exit(1)
