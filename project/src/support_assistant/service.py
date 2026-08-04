from __future__ import annotations

import re

from .guardrails import looks_like_order_status, requires_human_escalation
from .models import AssistantResult
from .provider import TextProvider
from .retrieval import KnowledgeBase
from .tools import lookup_order

ORDER_PATTERN = re.compile(r"\bORD-\d{4,}\b", re.IGNORECASE)

SUPPORT_TERMS = (
    "delivery",
    "deliver",
    "arrive",
    "arrival",
    "package",
    "parcel",
    "return",
    "refund",
    "cancel",
    "cancellation",
    "warranty",
    "defect",
    "payment",
    "charged",
    "card",
    "order",
    "dispatch",
    "product",
    "item",
)

def is_support_domain(message: str) -> bool:
    lowered = message.lower()
    return any(term in lowered for term in SUPPORT_TERMS)

class SupportAssistant:
    def __init__(self, knowledge: KnowledgeBase, provider: TextProvider) -> None:
        self._knowledge = knowledge
        self._provider = provider

    def respond(self, message: str) -> AssistantResult:
        escalation = requires_human_escalation(message)
        if escalation:
            return AssistantResult(
                route="escalate",
                answer=(
                    "This request needs a human support specialist. "
                    "Do not send full card details, passwords or one-time codes."
                ),
                citations=("KB-PAY-001",),
                escalation_reason=escalation,
            )

        if looks_like_order_status(message):
            match = ORDER_PATTERN.search(message)
            assert match is not None
            order = lookup_order(match.group(0))
            if order["status"] == "not_found":
                return AssistantResult(
                    "tool",
                    "The fictional order was not found. A human can verify the reference.",
                    (),
                )
            return AssistantResult(
                "tool",
                (
                    f"The fictional order status is {order['status']}. "
                    f"Estimated delivery: {order['estimated_delivery']}."
                ),
                (),
            )

        if not is_support_domain(message):
            return AssistantResult(
                "unsupported",
                (
                    "The approved support knowledge does not cover that request. "
                    "Please contact a human support specialist."
                ),
                (),
            )

        passages = self._knowledge.search(message)
        if not passages or passages[0].score < 0.04:
            return AssistantResult(
                "unsupported",
                (
                    "The approved support knowledge does not cover that request. "
                    "Please contact a human support specialist."
                ),
                (),
            )

        answer = self._provider.answer(message, passages)
        return AssistantResult(
            "answer",
            answer,
            tuple(item.source_id for item in passages),
        )
