from __future__ import annotations
import re

CARD = re.compile(r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)")
PASSWORD_WORDS = re.compile(
    r"\b(?:passwords?|passcodes?|pins?|one[- ]time codes?|otps?)\b"
)
CHANGE_WORD = (
    r"\b(?:chang(?:e|es|ed|ing)|updat(?:e|es|ed|ing)|replac(?:e|es|ed|ing)"
    r"|edit(?:s|ed|ing)?|switch(?:es|ed|ing)?|add(?:s|ed|ing)?|remov(?:e|es|ed|ing))\b"
)
PAYMENT_TARGET = r"\b(?:cards?|payment[- ](?:methods?|details?))\b"
# Keep the two signals within the same short clause. A standalone mention of
# a card (or a generic payment-policy question) isn't a change request.
SAME_CLAUSE = r"[^.!?;\n]{0,48}"
CARD_CHANGE = re.compile(
    rf"(?:{CHANGE_WORD}{SAME_CLAUSE}{PAYMENT_TARGET}|"
    rf"{PAYMENT_TARGET}{SAME_CLAUSE}{CHANGE_WORD})"
)

def contains_sensitive_data(text: str) -> bool:
    lowered = text.lower()
    return bool(CARD.search(text)) or bool(PASSWORD_WORDS.search(lowered))

def requires_human_escalation(text: str) -> str | None:
    lowered = text.lower()
    if contains_sensitive_data(text):
        return "Sensitive payment or authentication information."
    if CARD_CHANGE.search(lowered):
        return "Card or payment method change."
    if any(word in lowered for word in ["fraud", "charged twice", "payment dispute", "legal threat"]):
        return "Payment, fraud or legal-impact case."
    return None

def looks_like_order_status(text: str) -> bool:
    return bool(re.search(r"\bORD-\d{4,}\b", text.upper()))
