
import asyncio
import unittest
from unittest.mock import patch

from provider import generate
from chat import Conversation, chat_once
from w2stream import collect_stream
from tools_demo import dispatch_tool


class ProviderTests(unittest.TestCase):

    def test_mock_response(self):
        result = generate("Hello")
        self.assertEqual(result["mode"], "mock")
        self.assertTrue(result["text"])

    def test_blank_prompt_rejected(self):
        with self.assertRaises(ValueError):
            generate("   ")

    def test_oversized_prompt_rejected(self):
        with self.assertRaises(ValueError):
            generate("x" * 12001)

    def test_unknown_provider_rejected(self):
        with self.assertRaises(ValueError):
            generate("Hello", "unknown")

    def test_openai_missing_credentials(self):
        with patch.dict("os.environ", {}, clear=True):
            result = chat_once("Hello", "openai")
        self.assertFalse(result["ok"])
        self.assertIn("Configure OPENAI_API_KEY", result["text"])

    def test_empty_provider_response(self):
        with patch("provider.generate", return_value={
            "mode": "mock",
            "text": ""
        }):
            # Test the UI's handling of a simulated unusable response.
            with patch("chat.generate", side_effect=ValueError(
                "Provider returned no usable text."
            )):
                result = chat_once("Hello", "mock")

        self.assertFalse(result["ok"])
        self.assertIn("no usable text", result["text"])

    def test_simulated_provider_failure(self):
        with patch("chat.generate", side_effect=RuntimeError(
            "Simulated provider failure"
        )):
            result = chat_once("Hello", "mock")

        self.assertFalse(result["ok"])
        self.assertIn("Simulated provider failure", result["text"])


class ConversationTests(unittest.TestCase):

    def test_separate_conversations(self):
        first = Conversation("first")
        second = Conversation("second")

        first.add_turn("Question A", "Answer A")
        second.add_turn("Question B", "Answer B")

        self.assertEqual(len(first.history), 1)
        self.assertEqual(len(second.history), 1)
        self.assertEqual(first.history[0]["user"], "Question A")
        self.assertEqual(second.history[0]["user"], "Question B")

    def test_history_capped_at_five(self):
        conversation = Conversation("test")

        for i in range(7):
            conversation.add_turn(f"Question {i}", f"Answer {i}")

        self.assertEqual(len(conversation.history), 5)
        self.assertEqual(
            conversation.history[0]["user"], "Question 2"
        )
        self.assertEqual(
            conversation.history[-1]["user"], "Question 6"
        )


class StreamingTests(unittest.TestCase):

    def test_normal_stream(self):
        result = asyncio.run(collect_stream())

        self.assertTrue(result["ok"])
        self.assertEqual(result["text"], "Hello from a mock stream")

    def test_interrupted_stream(self):
        result = asyncio.run(collect_stream(interrupt=True))

        self.assertFalse(result["ok"])
        self.assertEqual(result["text"], "Hello")
        self.assertIn("interruption", result["error"])


class ToolTests(unittest.TestCase):

    def test_valid_tool(self):
        result = dispatch_tool("get_time_zone", {"city": "Tokyo"})

        self.assertTrue(result["ok"])
        self.assertEqual(
            result["result"]["time_zone"], "Asia/Tokyo"
        )

    def test_unknown_tool(self):
        result = dispatch_tool("unknown_tool", {})

        self.assertFalse(result["ok"])

    def test_invalid_tool_arguments(self):
        result = dispatch_tool("get_time_zone", {"city": 123})

        self.assertFalse(result["ok"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
