"""Run the optimized benchmark or compare results that already exist on disk."""

import argparse
import json
import math
import sys
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path
from statistics import mean


PART_B_DIR = Path(__file__).resolve().parents[1]
if not __package__:
    sys.path.insert(0, str(PART_B_DIR))

from app.assistant import answer
from baseline import save_results


@dataclass(frozen=True)
class Pricing:
    model: str
    input_usd_per_million: float
    output_usd_per_million: float
    usd_to_inr: float
    pricing_date: str


def run_optimized(questions_path: Path, output_path: Path) -> list[dict]:
    with questions_path.open(encoding="utf-8") as question_file:
        questions = [line.strip() for line in question_file if line.strip()]

    if not questions:
        raise ValueError(f"Question file is empty: {questions_path}")
    results = []
    for question in questions:
        results.append(answer(question))
        save_results(results, output_path)
    return results


def _token_average(counts: list[int | None]) -> float | None:
    # A missing provider count is unknown, so the full-denominator average is unknown.
    if not counts or None in counts:
        return None
    return mean(counts)


def _usage_counts(results: list[dict], key: str) -> tuple[list[int | None], list[int | None]]:
    # Baseline rows predate used_llm and always take the LLM route.
    attempted = [row.get(key) for row in results if row.get("used_llm") is not False]
    skipped_count = len(results) - len(attempted)
    return attempted + [0] * skipped_count, attempted


def summarize_results(results: list[dict], pricing: Pricing) -> dict:
    input_all, input_llm = _usage_counts(results, "input_tokens")
    output_all, output_llm = _usage_counts(results, "output_tokens")
    avg_input = _token_average(input_all)
    avg_output = _token_average(output_all)
    cost = None
    if avg_input is not None and avg_output is not None:
        cost = (
            (avg_input * pricing.input_usd_per_million + avg_output * pricing.output_usd_per_million)
            * pricing.usd_to_inr * 1_000 / 1_000_000
        )

    return {
        "questions": len(results),
        "llm_calls": sum("error" not in row and row.get("used_llm") is not False for row in results),
        "skipped_calls": sum("error" not in row and row.get("used_llm") is False for row in results),
        "failed_calls": sum("error" in row for row in results),
        "llm_attempts": len(input_llm),
        "avg_input_tokens_all": avg_input,
        "avg_output_tokens_all": avg_output,
        "avg_input_tokens_per_llm_call": _token_average(input_llm),
        "avg_output_tokens_per_llm_call": _token_average(output_llm),
        "missing_input_counts": input_llm.count(None),
        "missing_output_counts": output_llm.count(None),
        "avg_latency_s": mean(row["latency_s"] for row in results) if results else None,
        "estimated_inr_per_1000_questions": cost,
    }


def compare_results(baseline: list[dict], optimized: list[dict], pricing: Pricing) -> dict:
    if not baseline or [row["question"] for row in baseline] != [row["question"] for row in optimized]:
        raise ValueError("Results must contain the same non-empty question list in the same order.")
    return {
        "pricing": asdict(pricing),
        "baseline": summarize_results(baseline, pricing),
        "optimized": summarize_results(optimized, pricing),
    }


def format_summary(comparison: dict) -> str:
    rows = (
        ("Questions", "questions"),
        ("Successful LLM calls", "llm_calls"),
        ("Deterministic / skipped", "skipped_calls"),
        ("Failed questions", "failed_calls"),
        ("Questions routed to LLM", "llm_attempts"),
        ("Avg input tokens / question", "avg_input_tokens_all"),
        ("Avg output tokens / question", "avg_output_tokens_all"),
        ("Avg input tokens / LLM-routed question", "avg_input_tokens_per_llm_call"),
        ("Avg output tokens / LLM-routed question", "avg_output_tokens_per_llm_call"),
        ("Missing input counts", "missing_input_counts"),
        ("Missing output counts", "missing_output_counts"),
        ("Avg latency (s) / question", "avg_latency_s"),
        ("Est. cost / 1,000 questions (INR)", "estimated_inr_per_1000_questions"),
    )
    lines = [f"{'Metric':40} {'Baseline':>12} {'Optimized':>12}"]
    for label, key in rows:
        values = [comparison[version][key] for version in ("baseline", "optimized")]
        formatted = [
            "N/A" if value is None else str(value) if isinstance(value, int) else f"{value:.3f}"
            for value in values
        ]
        lines.append(f"{label:40} {formatted[0]:>12} {formatted[1]:>12}")
    lines.append("N/A means no applicable calls or incomplete token usage.")
    return "\n".join(lines)


def _nonnegative_price(value: str) -> float:
    number = float(value)
    if not math.isfinite(number) or number < 0:
        raise argparse.ArgumentTypeError("expected a finite, nonnegative number")
    return number


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("run-optimized", help="Run the optimized benchmark (calls Gemini when needed).")
    comparison = commands.add_parser("compare", help="Compare existing JSON results without calling Gemini.")
    comparison.add_argument("--model", required=True, help="Model used for both runs.")
    comparison.add_argument("--input-usd-per-million", required=True, type=_nonnegative_price)
    comparison.add_argument("--output-usd-per-million", required=True, type=_nonnegative_price)
    comparison.add_argument("--usd-to-inr", required=True, type=_nonnegative_price)
    comparison.add_argument("--pricing-date", required=True, type=date.fromisoformat)
    args = parser.parse_args(argv)

    if args.command == "run-optimized":
        output_path = PART_B_DIR / "results_optimized.json"
        results = run_optimized(PART_B_DIR / "eval" / "questions.txt", output_path)
        failures = sum("error" in result for result in results)
        print(f"Saved {len(results)} question results ({failures} errors) to {output_path}")
        return int(failures > 0)

    if args.usd_to_inr == 0:
        parser.error("--usd-to-inr must be greater than zero")
    pricing = Pricing(
        model=args.model,
        input_usd_per_million=args.input_usd_per_million,
        output_usd_per_million=args.output_usd_per_million,
        usd_to_inr=args.usd_to_inr,
        pricing_date=args.pricing_date.isoformat(),
    )
    try:
        with (PART_B_DIR / "results_baseline.json").open(encoding="utf-8") as input_file:
            baseline = json.load(input_file)
        with (PART_B_DIR / "results_optimized.json").open(encoding="utf-8") as input_file:
            optimized = json.load(input_file)
        report = compare_results(baseline, optimized, pricing)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Cannot compare results: {exc}\n")

    output_path = PART_B_DIR / "comparison.json"
    save_results(report, output_path)
    print(
        f"Model {pricing.model} | Pricing date {pricing.pricing_date} | "
        f"USD per 1M tokens: {pricing.input_usd_per_million:g} input, "
        f"{pricing.output_usd_per_million:g} output | INR per USD: {pricing.usd_to_inr:g}"
    )
    print(format_summary(report))
    print(f"Saved comparison to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
