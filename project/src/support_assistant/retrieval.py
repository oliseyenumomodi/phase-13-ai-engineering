from __future__ import annotations
import json
import re
from pathlib import Path
from .models import Passage

TOKEN = re.compile(r"[a-z0-9]+")

def tokens(text: str) -> set[str]:
    return set(TOKEN.findall(text.lower()))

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
            text_tokens = tokens(f"{item['title']} {item['text']}")
            union = query_tokens | text_tokens
            score = 0.0 if not union else len(query_tokens & text_tokens) / len(union)
            ranked.append(Passage(item["id"], item["title"], item["text"], score))
        return [item for item in sorted(ranked, key=lambda p: p.score, reverse=True)[:limit] if item.score > 0]
