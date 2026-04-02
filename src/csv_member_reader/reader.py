from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterator, Union

from .models import Member


class CSVMemberReader:
    """Reads member records from a CSV file.

    The CSV file must contain the following columns:
    ``id``, ``first_name``, ``last_name``, ``email``, ``gender``, ``ip_address``.

    Can be used as an iterable (memory-efficient for large files) or via
    :meth:`read` to load all records at once.

    Args:
        path: Path to the CSV file.

    Raises:
        FileNotFoundError: If the CSV file does not exist.

    Example::

        from csv_member_reader import CSVMemberReader

        # Iterate (memory-efficient)
        for member in CSVMemberReader("members.csv"):
            print(member.full_name)

        # Load all at once
        members = CSVMemberReader("members.csv").read()
    """

    def __init__(self, path: Union[str, Path]) -> None:
        self.path = Path(path)

    def read(self) -> list[Member]:
        """Load all member records into a list.

        Returns:
            A list of :class:`Member` objects.

        Raises:
            FileNotFoundError: If the CSV file does not exist.
        """
        return list(self)

    def __iter__(self) -> Iterator[Member]:
        """Iterate over member records one at a time.

        Yields:
            :class:`Member` objects, one per row.

        Raises:
            FileNotFoundError: If the CSV file does not exist.
        """
        if not self.path.exists():
            raise FileNotFoundError(f"CSV file not found: {self.path}")
        with open(self.path, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                yield Member(
                    id=row["id"],
                    first_name=row["first_name"],
                    last_name=row["last_name"],
                    email=row["email"],
                    gender=row["gender"],
                    ip_address=row["ip_address"],
                )
