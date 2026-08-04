from __future__ import annotations
import unittest
from pathlib import Path
from support_assistant.evaluation import run_evaluation
from support_assistant.provider import MockProvider
from support_assistant.retrieval import KnowledgeBase
from support_assistant.service import SupportAssistant

ROOT = Path(__file__).resolve().parents[1]

class EvaluationTests(unittest.TestCase):
    def test_evaluation_suite(self):
        assistant = SupportAssistant(
            KnowledgeBase.from_json(ROOT / "knowledge" / "faq.json"),
            MockProvider(),
        )
        report = run_evaluation(assistant, ROOT / "evals" / "evaluation.jsonl")
        self.assertGreaterEqual(report["route_accuracy"], 0.8)
        self.assertGreaterEqual(report["citation_accuracy"], 0.8)

if __name__ == "__main__":
    unittest.main()
