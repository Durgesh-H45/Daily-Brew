import httpx
from google import genai
from google.genai import errors, types

from . import config


class GeminiError(RuntimeError):
    """A Gemini failure with a message safe to include in benchmark results."""


def call_llm(system: str, user: str) -> tuple[str, int | None, int | None]:
    """Return answer text and provider-reported input and output token counts."""
    if not config.GEMINI_API_KEY or not config.GEMINI_MODEL:
        raise GeminiError("Set GEMINI_API_KEY and GEMINI_MODEL in part-b/.env.")

    http_options = types.HttpOptions(
        timeout=15_000,
        retry_options=types.HttpRetryOptions(
            attempts=3,
            initial_delay=1,
            max_delay=4,
            http_status_codes=[408, 429, 500, 502, 503, 504],
        ),
    )
    try:
        with genai.Client(
            api_key=config.GEMINI_API_KEY, vertexai=False, http_options=http_options
        ) as client:
            response = client.models.generate_content(
                model=config.GEMINI_MODEL,
                contents=user,
                config=types.GenerateContentConfig(system_instruction=system),
            )
    except errors.APIError as exc:
        raise GeminiError(f"Gemini request failed (HTTP {exc.code}).") from None
    except httpx.TransportError:
        raise GeminiError("Gemini request timed out or the connection failed.") from None

    text = response.text
    if not text or not text.strip():
        raise GeminiError("Gemini returned no answer text.")

    usage = response.usage_metadata
    if usage is None:
        return text, None, None
    return text, usage.prompt_token_count, usage.candidates_token_count
