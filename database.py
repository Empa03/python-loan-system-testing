"""Kopplar ihop session, repository och service för ett helt låneförsök."""

from sqlalchemy import Engine
from sqlalchemy.orm import Session

from loan_repository import LoanRepository
from loan_service import LoanService


def borrow_item_in_database(
    engine: Engine, borrower_id: int, item_id: int, loan_days: int | None
) -> None:
    # Sessionen är vår arbetsyta mot databasen. begin startar transaktionen.
    # Normal utgång gör commit. Ett undantag som lämnar blocket ger rollback.
    # Det yttre blocket stänger sedan sessionen.
    with Session(engine) as session, session.begin():
        # Repositoryt får sessionen. Servicen får repositoryt och fattar beslutet.
        service = LoanService(LoanRepository(session))
        service.borrow_item(borrower_id, item_id, loan_days)
