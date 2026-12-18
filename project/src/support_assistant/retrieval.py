from __future__ import annotations
import json
import re
from pathlib import Path
from .models import Passage

TOKEN = re.compile(r"[a-z0-9]+")
# The small teaching FAQ has known topics. Normalise ordinary wording rather
# than treating shared filler words as evidence of a policy match.
ALIASES = {
    "returns": "return", "returned": "return", "returning": "return",
    "deliver": "delivery", "delivers": "delivery", "delivered": "delivery",
    "shipping": "delivery", "shipment": "delivery",
    "arrive": "delivery", "arrives": "delivery", "arrival": "delivery",
    "cancels": "cancel", "cancelled": "cancel", "canceled": "cancel",
    "cancelling": "cancel", "canceling": "cancel", "cancellation": "cancel",
    "warranties": "warranty", "payments": "payment",
}
GENERIC_TITLE_TERMS = {"time", "times", "issue", "issues"}

def tokens(text: str) -> set[str]:
    return {ALIASES.get(word, word) for word in TOKEN.findall(text.lower())}


class KnowledgeBase:
    def __init__(self, passages: list[dict[str, str]]) -> None:
        self._passages = passages

    @classmethod
    def from_json(cls, path: Path) -> "KnowledgeBase":
        value = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(value, list):
            raise ValueError("Knowledge file must contain a list.")
        return cls(value)

    def search(self, query: str, limit: int = 3) -> list[Passage]:
        query_tokens = tokens(query)
        ranked: list[Passage] = []
        for item in self._passages:
            title_terms = tokens(item["title"]) - GENERIC_TITLE_TERMS
            topic_match = query_tokens & title_terms
            if not topic_match:
                continue

            text_tokens = title_terms | tokens(item["text"])
            overlap = len(query_tokens & text_tokens) / len(query_tokens | text_tokens)
            score = 0.7 * len(topic_match) / len(title_terms) + 0.3 * overlap
            ranked.append(Passage(item["id"], item["title"], item["text"], score))
        return sorted(ranked, key=lambda passage: passage.score, reverse=True)[:limit]
