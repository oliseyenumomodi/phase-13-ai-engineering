from __future__ import annotations
import os
from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel, Field

from .provider import MockProvider, OpenAIProvider
from .retrieval import KnowledgeBase
from .service import SupportAssistant

ROOT = Path(__file__).resolve().parents[2]
knowledge = KnowledgeBase.from_json(ROOT / "knowledge" / "faq.json")
provider = OpenAIProvider() if os.getenv("ASSISTANT_PROVIDER") == "openai" else MockProvider()
assistant = SupportAssistant(knowledge, provider)

app = FastAPI(title="AI Customer Support Assistant", version="1.0.0")

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)

@app.get("/health")
def health() -> dict[str, object]:
    return {"ok": True, "provider": provider.__class__.__name__}

@app.post("/chat")
def chat(request: ChatRequest) -> dict[str, object]:
    result = assistant.respond(request.message)
    return {
        "route": result.route,
        "answer": result.answer,
        "citations": result.citations,
        "escalationReason": result.escalation_reason,
    }
