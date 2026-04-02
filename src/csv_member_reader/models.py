from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Member:
    """Represents a single member record from a CSV file.

    Attributes:
        id: Unique identifier for the member.
        first_name: Member's first name.
        last_name: Member's last name.
        email: Member's email address.
        gender: Member's gender.
        ip_address: Member's IP address.
    """

    id: str
    first_name: str
    last_name: str
    email: str
    gender: str
    ip_address: str

    @property
    def full_name(self) -> str:
        """Returns the member's full name."""
        return f"{self.first_name} {self.last_name}"
