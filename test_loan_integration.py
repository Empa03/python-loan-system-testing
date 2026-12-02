"""Use a fresh SQLite file to check whether loans actually persist."""

import pytest
from sqlalchemy import URL, create_engine, select
from sqlalchemy.orm import Session

from database import borrow_item_in_database
from loan_repository import ActiveLoan, Base


@pytest.fixture
def engine(tmp_path):
    # pytest supplies a separate temporary directory to each test.
    database_file = tmp_path / "loans.sqlite"
    database_url = URL.create("sqlite", database=str(database_file))
    test_engine = create_engine(database_url)

    try:
        # Create an empty table from the SQLAlchemy model.
        Base.metadata.create_all(test_engine)
        # Pass the engine to the test, then resume here for cleanup.
        yield test_engine
    finally:
        # Release connections even if the test fails or is skipped.
        test_engine.dispose()


def test_new_database_contains_no_loan_for_item(engine):
    with Session(engine) as session:
        loan = session.get(ActiveLoan, 10)

    assert loan is None


def test_saved_loan_can_be_read_in_a_new_session(engine):
    

    # Act

    # This function owns the write session and its transaction.
    borrow_item_in_database(engine, 1, 10, 14)

    # Assert
    # Use a new session and check that the row exists before reading its fields.
    with Session(engine) as session:
        loan = session.get(ActiveLoan, 10)
        assert loan is not None
        assert loan.borrower_id == 1
        assert loan.item_id == 10
        assert loan.loan_days == 14
        # Check the borrower ID, item ID and loan duration.


def test_rejected_second_loan_preserves_the_original_row(engine):
    

    # Arrange
    # Commit the first loan before attempting the second one.
    borrow_item_in_database(engine, 1, 10, 14)

    # Act
    with pytest.raises(ValueError):
        borrow_item_in_database(engine, 2, 10, 7)
    # Add the second attempt here and check the expected exception.

    # Assert

    # Read all rows, so an unexpected extra row can also be detected.
    with Session(engine) as session:
        loans = session.scalars(select(ActiveLoan)).all()
        assert len(loans) == 1
        loan = loans[0]
        assert loan.borrower_id == 1
        assert loan.item_id == 10
        assert loan.loan_days == 14
        # Check the count before inspecting the first row's fields.
