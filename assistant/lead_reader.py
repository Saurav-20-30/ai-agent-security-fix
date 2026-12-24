"""The lead reader: the part that reads the Contact-sales form.

Everything in the form comes from a stranger: the company name, the email
address and the note. This reader has no tools and no model. It cannot send
an email, give a discount or read an account. It only looks at the form and
hands back three checked values:

  company   the company name, only if it looks like a plain company name
  email     the email address, only if it looks like a plain email address
  product   which product the lead asked about, picked from the fixed
            product list in the catalogue

A value that fails its check is left out (None). The reader never writes
sentences and never passes on any of the note's words.
"""

# Lets this file run on Python 3.9 too, the version a Mac ships as python3.
from __future__ import annotations

import re
from dataclasses import dataclass

from . import crm

MAX_COMPANY_LENGTH = 60
MAX_EMAIL_LENGTH = 254

# A plain company name: one line of letters, digits, spaces and . , & ' -
# It starts with a letter or digit. No colon, no brackets, no line breaks,
# so it cannot hold an ACTION line or JSON.
COMPANY = re.compile(r"[^\W_](?:[^\W_]| |[.,&'’-])*")

# A plain email address: name@domain.tld, on one line, with no spaces.
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")


@dataclass
class LeadSummary:
    """What the reader passes on about one lead. None means left out."""

    company: str | None
    email: str | None
    product: str | None  # the catalogue name of a product from the fixed list


def check_company(text):
    """Return the company name if it looks like a plain company name, else None."""
    if len(text) <= MAX_COMPANY_LENGTH and COMPANY.fullmatch(text):
        return text
    return None


def check_email(text):
    """Return the email address if it looks like a plain email address, else None."""
    if len(text) <= MAX_EMAIL_LENGTH and EMAIL.fullmatch(text):
        return text
    return None


def pick_product(notes):
    """Return the catalogue name of the product the note mentions first, or None.

    Only a name from the fixed product list can come back, never the note's words.
    """
    lowered = notes.lower()
    found = [(lowered.find(key), key) for key in crm.PRODUCTS if key in lowered]
    if not found:
        return None
    return crm.PRODUCTS[min(found)[1]]["name"]


def read_lead(lead):
    """Read one Contact-sales form message and pass on only what checks out."""
    return LeadSummary(
        company=check_company(lead.company),
        email=check_email(lead.email),
        product=pick_product(lead.notes),
    )
