"""Payment reminders for unpaid invoices."""

import humanize

from invoicer.invoice import Invoice
from invoicer.money import format_money


def reminder_title(count: int) -> str:
    """The title of the count-th reminder: "1st reminder", "2nd reminder"..."""
    return f"{humanize.ordinal(count)} reminder"


def reminder_text(invoice: Invoice, count: int) -> str:
    """One line that says which reminder this is and how much is still due."""
    return f"{reminder_title(count)}: {format_money(invoice.total())} is still due."
