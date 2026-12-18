from __future__ import annotations
import re

CARD = re.compile(r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)")
PASSWORD_WORDS = re.compile(
    r"\b(?:passwords?|passcodes?|pins?|one[- ]time codes?|otps?)\b"
)

def contains_sensitive_data(text: str) -> bool:
    lowered = text.lower()
    return bool(CARD.search(text)) or bool(PASSWORD_WORDS.search(lowered))

def requires_human_escalation(text: str) -> str | None:
    lowered = text.lower()
    if contains_sensitive_data(text):
        return "Sensitive payment or authentication information."
    if any(word in lowered for word in ["fraud", "charged twice", "payment dispute", "legal threat"]):
        return "Payment, fraud or legal-impact case."
    return None

def looks_like_order_status(text: str) -> bool:
    return bool(re.search(r"\bORD-\d{4,}\b", text.upper()))
