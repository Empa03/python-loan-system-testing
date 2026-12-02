"""Check loan decisions and observe their effect on a list in memory."""

import pytest

from loan_service import LoanService


class FakeRepository:
    """Replace database access with a list for the service tests."""

    def __init__(self):
        # Each entry stores the borrower ID, item ID and loan duration.
        self.loans: list[tuple[int, int, int]] = []

    def has_active_loan(self, item_id: int) -> bool:
        # Only the item ID matters here. any() stops at the first match.
        return any(stored_item_id == item_id for _, stored_item_id, _ in self.loans)

    def add_loan(self, borrower_id: int, item_id: int, loan_days: int) -> None:
        # The service uses the same method name with either repository.
        self.loans.append((borrower_id, item_id, loan_days))


def test_available_item_is_recorded():
    repository = FakeRepository()
    service = LoanService(repository)

    service.borrow_item(borrower_id=1, item_id=10, loan_days=14)

    assert repository.loans == [(1, 10, 14)]


def test_rejected_second_loan_leaves_the_original_loan():
    repository = FakeRepository()
    service = LoanService(repository)
    service.borrow_item(borrower_id=1, item_id=10, loan_days=14)

    # Put only the call that should fail inside this block.
    with pytest.raises(ValueError, match="Exemplaret är redan utlånat"):
        service.borrow_item(borrower_id=2, item_id=10, loan_days=7)

    # Check the whole list after catching the expected exception.
    assert repository.loans == [(1, 10, 14)]


def test_zero_days_are_rejected_without_recording_loan():
    # Arrange
    # A new fake has no active loans, so the item is available.
    repository = FakeRepository()
    service = LoanService(repository)

    # Act
    with pytest.raises(ValueError):
        service.borrow_item(borrower_id=1, item_id=10, loan_days=0)
    # Use the service to try a zero-day loan. Expect the appropriate error.

    # Assert
    assert repository.loans == []
    # Compare the entire list after the attempted loan.

def test_decimal_does_not_create_a_loan():
    repository = FakeRepository()
    service = LoanService(repository)

    with pytest.raises(ValueError):
        service.borrow_item(1, 10, 1.5)
    assert repository.loans == []

def test_true_does_not_create_a_loan():
    repository = FakeRepository()
    service = LoanService(repository)

    with pytest.raises(ValueError):
        service.borrow_item(1, 10, True)
    assert repository.loans == []
    
