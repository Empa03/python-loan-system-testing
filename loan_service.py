"""Beslut och ordningsföljd för ett låneförsök."""

from domain import can_borrow, is_valid_loan_days


class LoanService:
    def __init__(self, repository):
        # Den som skapar servicen skickar in ett repository. Servicen använder
        # dess metoder och behöver ingen SQLAlchemy-session.
        self.repository = repository

    def borrow_item(self, borrower_id: int, item_id: int, loan_days: int | None) -> None:
        # Avbryt vid första avslaget. I steg 4 samlar du den här regeln i domänen.
        if not is_valid_loan_days(loan_days):
            raise ValueError("Lånetiden måste vara minst en dag")

        # Repositoryt tar reda på om exemplaret är upptaget. Domänregeln avgör
        # om det resultatet tillåter ett lån.
        if not can_borrow(self.repository.has_active_loan(item_id)):
            raise ValueError("Exemplaret är redan utlånat")

        # Först när båda kontrollerna har passerat ber vi repositoryt lägga till lånet.
        self.repository.add_loan(borrower_id, item_id, loan_days)
