from __future__ import annotations
import re

ORDERS = {
    "ORD-1001": {"status": "dispatched", "estimated_delivery": "2026-08-06"},
    "ORD-1002": {"status": "processing", "estimated_delivery": "2026-08-08"},
}

def lookup_order(order_id: str) -> dict[str, str]:
    normalised = order_id.upper().strip()
    if not re.fullmatch(r"ORD-\d{4,}", normalised):
        raise ValueError("Invalid fictional order identifier.")
    result = ORDERS.get(normalised)
    if result is None:
        return {"status": "not_found", "estimated_delivery": ""}
    return dict(result)
