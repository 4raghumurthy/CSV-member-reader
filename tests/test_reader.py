import pytest
from pathlib import Path

from csv_member_reader import CSVMemberReader, Member

FIXTURE_CSV = Path(__file__).parent / "fixtures" / "members.csv"


def test_read_returns_list():
    members = CSVMemberReader(FIXTURE_CSV).read()
    assert isinstance(members, list)
    assert len(members) == 3


def test_member_type():
    members = CSVMemberReader(FIXTURE_CSV).read()
    assert all(isinstance(m, Member) for m in members)


def test_member_fields():
    members = CSVMemberReader(FIXTURE_CSV).read()
    m = members[0]
    assert m.id == "1"
    assert m.first_name == "John"
    assert m.last_name == "Smith"
    assert m.email == "john.smith@example.com"
    assert m.gender == "Male"
    assert m.ip_address == "192.168.1.1"


def test_full_name():
    members = CSVMemberReader(FIXTURE_CSV).read()
    assert members[0].full_name == "John Smith"
    assert members[1].full_name == "Jane Doe"


def test_iterate():
    count = sum(1 for _ in CSVMemberReader(FIXTURE_CSV))
    assert count == 3


def test_accepts_string_path():
    members = CSVMemberReader(str(FIXTURE_CSV)).read()
    assert len(members) == 3


def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        list(CSVMemberReader("nonexistent.csv"))
