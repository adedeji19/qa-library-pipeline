"""Tests for validation.py.

TODO: Implement this test once validate_isbn is implemented in
src/data_processing/validation.py.
"""

from data_processing.validation import validate_isbn


def test_valid_isbn():
    assert validate_isbn("9780306406157") == "9780306406157"


def test_invalid_isbn():
    assert validate_isbn("not-an-isbn") is None


def test_wrong_length():
    assert validate_isbn("123456789") is None
   