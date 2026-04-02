from __future__ import annotations

import sys

from . import CSVMemberReader


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: csv-member-reader <path-to-csv>", file=sys.stderr)
        sys.exit(1)

    path = sys.argv[1]
    try:
        for member in CSVMemberReader(path):
            print(member.full_name)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
