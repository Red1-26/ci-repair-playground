from decimal import Decimal

from invoicer.invoice import Invoice, Line
from invoicer.reminders import reminder_text, reminder_title


def test_reminder_titles_are_ordinal() -> None:
    assert reminder_title(1) == "1st reminder"
    assert reminder_title(2) == "2nd reminder"
    assert reminder_title(11) == "11th reminder"


def test_reminder_text_gives_the_amount_still_due() -> None:
    invoice = Invoice(lines=(Line("A5 notebook", Decimal("3.50"), 2),))
    assert reminder_text(invoice, 3) == "3rd reminder: 8.40 EUR is still due."
