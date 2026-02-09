from app.core.intents import (
    DOCUMENT_QUERY, ACTION_QUERY, FORBIDDEN_QUERY, UNKNOWN_QUERY
)
from app.core.actions import FORBIDDEN_KEYWORDS

def detect_intent(message: str) -> str:
    msg = message.lower()

    if any(k in msg for k in FORBIDDEN_KEYWORDS):
        return FORBIDDEN_QUERY

    if any(k in msg for k in [
        "how much spent", "last 30 days", "transactions", "orders", "customer id", "user id"
    ]):
        return ACTION_QUERY

    if any(k in msg for k in [
        "payment failed", "refund", "policy", "support", "contact", "help"
    ]):
        return DOCUMENT_QUERY

    return UNKNOWN_QUERY
