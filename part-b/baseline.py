# baseline.py: the naive version. Sends the WHOLE knowledge base every time.
import glob
import json
import os
import time
from pathlib import Path
from tempfile import NamedTemporaryFile

import httpx
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types


PART_B_DIR = Path(__file__).resolve().parent


def load_kb():
    kb_dir = PART_B_DIR / "kb"
    entries = []
    for name in sorted(glob.glob("*", root_dir=kb_dir)):
        path = kb_dir / name
        if path.is_file():
            with path.open(encoding="utf-8") as entry_file:
                entries.append(entry_file.read() + "\n")

    text = "".join(entries)
    if not text.strip():
        raise RuntimeError(f"Knowledge base is empty: {kb_dir}")
    return text


SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew
coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you
are not sure and offer to connect the customer to the support team.
Never give medical advice.

KNOWLEDGE BASE:
{kb}
"""


def call_llm(system, user):
    """Return the Gemini answer and provider-reported input and output tokens."""
    load_dotenv(PART_B_DIR / ".env")
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model = os.getenv("GEMINI_MODEL", "").strip()
    if not api_key or not model:
        raise RuntimeError("Set GEMINI_API_KEY and GEMINI_MODEL in part-b/.env.")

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
        with genai.Client(api_key=api_key, vertexai=False, http_options=http_options) as client:
            response = client.models.generate_content(
                model=model,
                contents=user,
                config=types.GenerateContentConfig(system_instruction=system),
            )
    except errors.APIError as exc:
        raise RuntimeError(f"Gemini request failed (HTTP {exc.code}).") from None
    except httpx.TransportError:
        raise RuntimeError("Gemini request timed out or the connection failed.") from None

    answer_text = response.text
    if not answer_text or not answer_text.strip():
        raise RuntimeError("Gemini returned no answer text.")

    usage = response.usage_metadata
    if usage is None:
        return answer_text, None, None
    return answer_text, usage.prompt_token_count, usage.candidates_token_count


def answer(question):
    start = time.perf_counter()
    system = SYSTEM_PROMPT.format(kb=load_kb())
    result = {"question": question, "answer": None, "input_tokens": None, "output_tokens": None}
    try:
        text, tok_in, tok_out = call_llm(system, question)
    except RuntimeError as exc:
        result["error"] = str(exc)
    except Exception as exc:
        result["error"] = f"Unexpected Gemini request failure ({type(exc).__name__})."
    else:
        result.update(answer=text, input_tokens=tok_in, output_tokens=tok_out)
    result["latency_s"] = time.perf_counter() - start
    return result


def save_results(results, path):
    # Replace the checkpoint only after the complete JSON snapshot has been written.
    output = NamedTemporaryFile(dir=path.parent, encoding="utf-8", mode="w", delete=False)
    temporary_path = Path(output.name)
    try:
        with output:
            json.dump(results, output, indent=2, ensure_ascii=False)
            output.write("\n")
        temporary_path.replace(path)
    finally:
        temporary_path.unlink(missing_ok=True)


def main():
    with (PART_B_DIR / "eval" / "questions.txt").open(encoding="utf-8") as question_file:
        questions = [q.strip() for q in question_file if q.strip()]

    output_path = PART_B_DIR / "results_baseline.json"
    results = []
    if not questions:
        load_kb()
        save_results(results, output_path)
    for question in questions:
        results.append(answer(question))
        save_results(results, output_path)

    failures = sum("error" in result for result in results)
    print(f"Done. Saved {len(results)} question results ({failures} errors) to {output_path}")
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
