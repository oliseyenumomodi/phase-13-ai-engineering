from __future__ import annotations
from dataclasses import dataclass
from typing import Literal

Route = Literal["answer", "tool", "escalate", "unsupported"]

@dataclass(frozen=True, slots=True)
class Passage:
    source_id: str
    title: str
    text: str
    score: float

@dataclass(frozen=True, slots=True)
class AssistantResult:
    route: Route
    answer: str
    citations: tuple[str, ...]
    escalation_reason: str | None = None
