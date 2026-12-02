"""Regler för biblioteket som kan testas utan databas eller service."""


def is_valid_loan_days(days: int | None) -> bool:
    """Avgör om lånetiden får användas enligt startkodens kontroll."""    
    # int | None anger vilka värden funktionen väntar sig. Python kontrollerar
    # inte typen automatiskt. I steg 4 får du testa vad som faktiskt godkänns.
    # and avbryter när vänsterledet är falskt, så None jämförs aldrig med 0.
    return type(days) is int and days > 0


def can_borrow(has_active_loan: bool) -> bool:
    # Samma regel används oavsett om uppslaget gjordes i en lista eller i SQL.
    return not has_active_loan
