from functools import cache
from time import perf_counter

from .llm import GeminiError, call_llm
from .prompts import build_prompts
from .retrieval import BM25Retriever
from .safety import UNKNOWN_REPLY, check_safety


@cache
def _get_retriever() -> BM25Retriever:
    # Index the KB on the first retrieval and reuse it for this process.
    return BM25Retriever()


def answer(question: str) -> dict:
    """Answer a question and report its route, token usage, and end-to-end latency."""
    start = perf_counter()
    result = {
        "question": question,
        "answer": UNKNOWN_REPLY,
        "input_tokens": 0,
        "output_tokens": 0,
        "retrieved_ids": [],
        "used_llm": False,
        "route": "safety",
    }
    try:
        decision = check_safety(question)
        entries = []
        if decision.reply is None:
            result["route"] = "retrieval"
            entries = _get_retriever().retrieve(question)
            result["retrieved_ids"] = [entry.id for entry in entries]
            decision = check_safety(question, has_relevant_entries=bool(entries))

        if decision.reply is not None:
            result.update(answer=decision.reply, route=decision.reason)
        else:
            result["route"] = "llm"
            system, user = build_prompts(question, entries, angry=decision.angry)
            result.update(used_llm=True, input_tokens=None, output_tokens=None)
            text, input_tokens, output_tokens = call_llm(system, user)
            result.update(answer=text, input_tokens=input_tokens, output_tokens=output_tokens)
    except GeminiError as exc:
        result["error"] = str(exc)
    except Exception as exc:
        result["error"] = f"Unexpected {result['route']} failure ({type(exc).__name__})."

    result["latency_s"] = perf_counter() - start
    return result
