from __future__ import annotations
import unittest
from pathlib import Path

from support_assistant.provider import MockProvider
from support_assistant.retrieval import KnowledgeBase
from support_assistant.service import SupportAssistant
from support_assistant.tools import lookup_order

ROOT = Path(__file__).resolve().parents[1]

class AssistantTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        knowledge = KnowledgeBase.from_json(ROOT / "knowledge" / "faq.json")
        cls.assistant = SupportAssistant(knowledge, MockProvider())

    def test_answers_grounded_delivery_question(self):
        result = self.assistant.respond("How long does standard delivery take?")
        self.assertEqual(result.route, "answer")
        self.assertIn("KB-DEL-001", result.citations)

    def test_escalates_sensitive_payment_data(self):
        result = self.assistant.respond("My card is 4111111111111111, fix the payment")
        self.assertEqual(result.route, "escalate")
        self.assertIn("Do not send", result.answer)

    def test_uses_order_tool(self):
        result = self.assistant.respond("Where is order ORD-1001?")
        self.assertEqual(result.route, "tool")
        self.assertIn("dispatched", result.answer)

    def test_rejects_invalid_order_identifier(self):
        with self.assertRaises(ValueError):
            lookup_order("wrong")

    def test_unsupported_question(self):
        result = self.assistant.respond("What is the weather tomorrow?")
        self.assertEqual(result.route, "unsupported")

    def test_general_question_is_outside_support_domain(self):
        result = self.assistant.respond("Explain photosynthesis")
        self.assertEqual(result.route, "unsupported")

if __name__ == "__main__":
    unittest.main()
