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
        self.assertEqual(result.citations[0], "KB-DEL-001")
        self.assertIn("3 to 5 business days", result.answer)

    def test_returns_paraphrases_use_return_policy(self):
        for question in (
            "Can I return an unused item after 10 days?",
            "What is your return policy?",
            "How many days do I have to return an unused product?",
        ):
            with self.subTest(question=question):
                result = self.assistant.respond(question)
                self.assertEqual(result.route, "answer")
                self.assertEqual(result.citations[0], "KB-RET-001")
                self.assertIn("within 14 days", result.answer)

    def test_delivery_paraphrases_do_not_match_warranty_or_pin(self):
        for question in (
            "What is the delivery time?",
            "What are your shipping times?",
            "When will it arrive?",
        ):
            with self.subTest(question=question):
                result = self.assistant.respond(question)
                self.assertEqual(result.route, "answer")
                self.assertEqual(result.citations[0], "KB-DEL-001")
                self.assertIn("3 to 5 business days", result.answer)

    def test_sensitive_pin_still_escalates(self):
        result = self.assistant.respond("My PIN is 1234. Can you assist?")
        self.assertEqual(result.route, "escalate")

    def test_generic_product_mention_does_not_guess_policy(self):
        result = self.assistant.respond("What colour is this product?")
        self.assertEqual(result.route, "unsupported")
        self.assertEqual(result.citations, ())

    def test_escalates_sensitive_payment_data(self):
        result = self.assistant.respond("My card is 4111111111111111, fix the payment")
        self.assertEqual(result.route, "escalate")
        self.assertIn("Do not send", result.answer)

    def test_payment_detail_change_goes_to_human_before_order_lookup(self):
        for question in (
            "Can I change a card detail?",
            "Can I update the payment method for order ORD-1001?",
            "My card details need updating.",
            "I'd like to replace my debit card.",
            "Can I add another card to my account?",
        ):
            with self.subTest(question=question):
                result = self.assistant.respond(question)
                self.assertEqual(result.route, "escalate")
                self.assertEqual(result.citations, ("KB-PAY-001",))
                self.assertEqual(result.escalation_reason, "Card or payment method change.")
                self.assertIn("Do not send full card details", result.answer)

    def test_payment_policy_lookup_can_still_be_answered(self):
        result = self.assistant.respond("What does the payment policy say?")
        self.assertEqual(result.route, "answer")
        self.assertEqual(result.citations[0], "KB-PAY-001")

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
