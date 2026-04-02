"""
csv-member-reader: A Python library for reading member records from CSV files.
"""

from .models import Member
from .reader import CSVMemberReader

__all__ = ["CSVMemberReader", "Member"]
__version__ = "0.1.0"
