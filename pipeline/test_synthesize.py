import os
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from pipeline import synthesize


class ProviderFallbackTests(unittest.TestCase):
    def test_openai_uses_responses_api(self):
        response = SimpleNamespace(
            output_text="resultado",
            usage=SimpleNamespace(total_tokens=42),
        )
        with (
            patch.dict(os.environ, {"OPENAI_KEY": "openai-key"}, clear=True),
            patch("builtins.print"),
            patch("openai.OpenAI") as openai_client,
        ):
            openai_client.return_value.responses.create.return_value = response
            result = synthesize._call_openai(
                "system",
                "user",
                "Test",
                max_tokens=1234,
            )

        self.assertEqual(result, "resultado")
        openai_client.assert_called_once_with(api_key="openai-key")
        openai_client.return_value.responses.create.assert_called_once_with(
            model="gpt-5.4-mini",
            input=[
                {"role": "system", "content": "system"},
                {"role": "user", "content": "user"},
            ],
            max_output_tokens=1234,
        )

    def test_groq_is_used_first(self):
        env = {
            "OPENAI_KEY": "openai-key",
            "GROQ_API_KEY": "groq-key",
            "GEMINI_API_KEY": "gemini-key",
            "COPILOT_GITHUB_TOKEN": "copilot-token",
        }
        with (
            patch.dict(os.environ, env, clear=True),
            patch("builtins.print"),
            patch.object(synthesize, "_call_groq", return_value="groq") as groq,
            patch.object(synthesize, "_call_gemini") as gemini,
            patch.object(synthesize, "_call_copilot_provider") as copilot,
            patch.object(synthesize, "_call_openai") as openai,
        ):
            result = synthesize._call_llm("system", "user", "Test")

        self.assertEqual(result, "groq")
        groq.assert_called_once()
        gemini.assert_not_called()
        copilot.assert_not_called()
        openai.assert_not_called()

    def test_copilot_is_used_when_groq_fails_and_gemini_is_skipped_by_default(self):
        env = {"GROQ_API_KEY": "groq-key", "GEMINI_API_KEY": "gemini-key", "COPILOT_GITHUB_TOKEN": "copilot-token"}
        with (
            patch.dict(os.environ, env, clear=True),
            patch("builtins.print"),
            patch.object(synthesize, "_call_groq", return_value=None) as groq,
            patch.object(synthesize, "_call_gemini") as gemini,
            patch.object(synthesize, "_call_copilot_provider", return_value="copilot") as copilot,
        ):
            result = synthesize._call_llm("system", "user", "Test")

        self.assertEqual(result, "copilot")
        groq.assert_called_once()
        gemini.assert_not_called()
        copilot.assert_called_once()

    def test_copilot_is_the_last_fallback(self):
        env = {
            "GROQ_API_KEY": "groq-key",
            "GEMINI_API_KEY": "gemini-key",
            "COPILOT_GITHUB_TOKEN": "copilot-token",
        }
        with (
            patch.dict(os.environ, env, clear=True),
            patch("builtins.print"),
            patch("time.sleep"),
            patch.object(synthesize, "_call_groq", return_value=None),
            patch.object(synthesize, "_call_gemini", return_value=None),
            patch.object(synthesize, "_call_copilot_provider", return_value="copilot") as copilot,
        ):
            result = synthesize._call_llm("system", "user", "Test")

        self.assertEqual(result, "copilot")
        copilot.assert_called_once()

    def test_openai_only_runs_when_named(self):
        env = {"OPENAI_KEY": "openai-key", "LLM_PROVIDER_ORDER": "openai"}
        with (
            patch.dict(os.environ, env, clear=True),
            patch("builtins.print"),
            patch.object(synthesize, "_call_openai", return_value="openai") as openai,
        ):
            result = synthesize._call_llm("system", "user", "Test")

        self.assertEqual(result, "openai")
        openai.assert_called_once()

    def test_groq_uses_current_model_and_output_cap(self):
        response = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="ok"))],
            usage=SimpleNamespace(total_tokens=10),
        )
        with (
            patch.dict(os.environ, {"GROQ_API_KEY": "groq-key"}, clear=True),
            patch("builtins.print"),
            patch("openai.OpenAI") as groq_client,
        ):
            groq_client.return_value.chat.completions.create.return_value = response
            result = synthesize._call_groq("system", "user", "Test", max_tokens=6000)

        self.assertEqual(result, "ok")
        kwargs = groq_client.return_value.chat.completions.create.call_args.kwargs
        self.assertEqual(kwargs["model"], "openai/gpt-oss-120b")
        self.assertEqual(kwargs["max_tokens"], 2500)

    def test_no_provider_returns_none(self):
        with (
            patch.dict(os.environ, {}, clear=True),
            patch("builtins.print"),
            patch.object(synthesize, "_call_openai") as openai,
            patch.object(synthesize, "_call_groq") as groq,
            patch.object(synthesize, "_call_azure_openai") as azure,
        ):
            result = synthesize._call_llm("system", "user", "Test")

        self.assertIsNone(result)
        openai.assert_not_called()
        groq.assert_not_called()
        azure.assert_not_called()


if __name__ == "__main__":
    unittest.main()
