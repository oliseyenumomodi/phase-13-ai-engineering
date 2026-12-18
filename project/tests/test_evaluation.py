from __future__ import annotations
import unittest
from tempfile import TemporaryDirectory
from unittest.mock import Mock
from pathlib import Path
from support_assistant.evaluation import run_evaluation
from support_assistant.models import AssistantResult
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
        self.assertEqual(report["route_accuracy"], 1.0)
        self.assertEqual(report["citation_accuracy"], 1.0)

    def test_expected_source_in_second_place_is_not_a_pass(self):
        assistant = Mock(spec=SupportAssistant)
        assistant.respond.return_value = AssistantResult(
            "answer", "Cancellation policy.", ("KB-CAN-001", "KB-RET-001")
        )
        with TemporaryDirectory() as directory:
            dataset = Path(directory) / "eval.jsonl"
            dataset.write_text(
                '{"id":"return","message":"Return policy?",'
                '"expected_route":"answer","required_source":"KB-RET-001"}\n',
                encoding="utf-8",
            )
            report = run_evaluation(assistant, dataset)
        self.assertEqual(report["route_accuracy"], 1.0)
        self.assertEqual(report["citation_accuracy"], 0.0)
        self.assertFalse(report["outcomes"][0]["citation_ok"])

if __name__ == "__main__":
    unittest.main()
