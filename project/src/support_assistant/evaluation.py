from __future__ import annotations
import json
from pathlib import Path
from .service import SupportAssistant

def run_evaluation(assistant: SupportAssistant, dataset: Path) -> dict[str, object]:
    records = [
        json.loads(line) for line in dataset.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    outcomes = []
    correct_route = 0
    citation_required = 0
    citation_correct = 0

    for record in records:
        result = assistant.respond(record["message"])
        route_ok = result.route == record["expected_route"]
        correct_route += int(route_ok)
        required = record.get("required_source")
        primary_citation = result.citations[0] if result.citations else None
        citation_ok = None if not required else primary_citation == required
        if required:
            citation_required += 1
            citation_correct += int(citation_ok is True)
        outcomes.append({
            "id": record["id"],
            "route": result.route,
            "route_ok": route_ok,
            "citations": result.citations,
            "required_source": required,
            "primary_citation": primary_citation,
            "citation_ok": citation_ok,
        })

    return {
        "cases": len(records),
        "route_accuracy": correct_route / len(records) if records else 0,
        "citation_accuracy": citation_correct / citation_required if citation_required else 1,
        "outcomes": outcomes,
    }
