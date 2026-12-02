"""SQLAlchemy-mappning och databasåtkomst för aktiva lån."""

from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    # Samlar mappningarna. Testet använder Base.metadata för att skapa tabellen.
    pass


class ActiveLoan(Base):
    __tablename__ = "active_loans"

    # Varje ActiveLoan-objekt motsvarar en rad. Mapped[int] beskriver de
    # heltalsfält SQLAlchemy mappar till tabellkolumner.
    # item_id är primärnyckel. Databasen kan därför ha högst en rad per exemplar.
    # ID:t kommer från låneförsöket och ska inte genereras av databasen.
    item_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=False)
    borrower_id: Mapped[int]
    loan_days: Mapped[int]


class LoanRepository:
    def __init__(self, session: Session):
        # Skrivfunktionen i database.py har öppnat sessionen. Samma session
        # används här för både uppslaget och skrivningen i ett låneförsök.
        self.session = session

    def has_active_loan(self, item_id: int) -> bool:
        # get söker på primärnyckeln, alltså exemplar-ID här. Ingen rad ger None.
        return self.session.get(ActiveLoan, item_id) is not None

    def add_loan(self, borrower_id: int, item_id: int, loan_days: int) -> None:
        # add registrerar det nya objektet för skrivning. Transaktionen som
        # öppnades i database.py ansvarar för när ändringen bekräftas.
        self.session.add(
            ActiveLoan(item_id=item_id, borrower_id=borrower_id, loan_days=loan_days)
        )
