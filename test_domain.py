"""Check the loan-duration rule directly, without a service or database."""

import pytest

from domain import is_valid_loan_days


def test_positive_days_are_allowed():
    assert is_valid_loan_days(14) is True


def test_zero_days_are_rejected():
    # Arrange
    days = 0

    # Act
    result = is_valid_loan_days(days)

    # Assert
    assert result is False


def test_negative_days_are_rejected():
    assert is_valid_loan_days(-1) is False


def test_one_day_is_accepted():
    # Arrange
    days = 1
    # Choose the smallest allowed loan duration.

    # Act
    result = is_valid_loan_days(days)
    # Call the same domain rule as the zero-day test.

    # Assert
    assert result is True
    # Check that the boundary value is accepted.
    


def test_missing_days_are_rejected():
    # Arrange
    days = None
    # Use the Python value that represents missing input.

    # Act
    result = is_valid_loan_days(days)
    # Call the domain rule with that value.

    # Assert
    assert result is False
    # Check that a missing duration is rejected.

def test_decimal_days_are_rejected():
    assert is_valid_loan_days(1.5) is False 

def test_true_days_are_rejected():
    assert is_valid_loan_days(True) is False
