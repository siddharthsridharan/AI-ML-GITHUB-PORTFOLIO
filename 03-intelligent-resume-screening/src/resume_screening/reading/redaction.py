"""Remove contact details and labelled personal details."""

from __future__ import annotations

import re

PERSONAL_LINE = re.compile(
    r"^\s*(?:name|date of birth|dob|birth date|age|gender|sex|pronouns|nationality|religion|caste|"
    r"marital status|father'?s name|mother'?s name|address|passport(?: no| number)?)\s*[:\-–].*$",
    re.IGNORECASE | re.MULTILINE,
)
CONTACT = re.compile(
    r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"  # email
    r"|(?:https?://|www\.)\S+"  # web address
    r"|\b(?:linkedin|github)\.com/\S+"
    r"|(?<!\w)\+?\d(?:[\s().-]?\d){9,13}(?!\w)",  # phone: 10 to 14 digits
    re.IGNORECASE,
)


def redact(text: str) -> tuple[str, int]:
    """Return the text without those details, and how many were removed.

    A name written without a label, such as a heading, cannot be found reliably.
    """
    text, lines = PERSONAL_LINE.subn("", text)
    text, contacts = CONTACT.subn("[removed]", text)
    return "\n".join(line for line in text.splitlines() if line.strip()), lines + contacts
