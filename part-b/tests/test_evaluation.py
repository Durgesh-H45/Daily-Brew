import json
from unittest.mock import Mock

import pytest

from eval import evaluation


PRICING = evaluation.Pricing("fixture-model", 0.50, 2.00, 80.0, "2026-12-14")


def test_legacy_baseline_token_averages_and_cost():
    rows = [
        {"input_tokens": 800, "output_tokens": 400, "latency_s": 0.5},
        {"input_tokens": 1200, "output_tokens": 600, "latency_s": 1.5},
    ]

    metrics = evaluation.summarize_results(rows, PRICING)

    assert metrics["llm_calls"] == metrics["llm_attempts"] == 2
    assert metrics["skipped_calls"] == metrics["failed_calls"] == 0
    assert metrics["avg_input_tokens_all"] == metrics["avg_input_tokens_per_llm_call"] == 1000
    assert metrics["avg_output_tokens_all"] == metrics["avg_output_tokens_per_llm_call"] == 500
    assert metrics["avg_latency_s"] == 1.0
    assert metrics["estimated_inr_per_1000_questions"] == pytest.approx(120.0)


def test_skipped_call_counts_as_zero_only_in_overall_average():
    rows = [
        {"used_llm": True, "input_tokens": 1000, "output_tokens": 500, "latency_s": 0.9},
        {"used_llm": False, "input_tokens": None, "output_tokens": None, "latency_s": 0.1},
    ]

    metrics = evaluation.summarize_results(rows, PRICING)

    assert metrics["llm_calls"] == metrics["llm_attempts"] == metrics["skipped_calls"] == 1
    assert metrics["avg_input_tokens_all"] == 500
    assert metrics["avg_output_tokens_all"] == 250
    assert metrics["avg_input_tokens_per_llm_call"] == 1000
    assert metrics["avg_output_tokens_per_llm_call"] == 500
    assert metrics["missing_input_counts"] == metrics["missing_output_counts"] == 0
    assert metrics["avg_latency_s"] == pytest.approx(0.5)
    assert metrics["estimated_inr_per_1000_questions"] == pytest.approx(60.0)


def test_all_skipped_gives_zero_cost_and_no_per_llm_average():
    metrics = evaluation.summarize_results([{"used_llm": False, "latency_s": 0.01}], PRICING)

    assert metrics["skipped_calls"] == 1
    assert metrics["llm_attempts"] == 0
    assert metrics["avg_input_tokens_all"] == metrics["avg_output_tokens_all"] == 0
    assert metrics["avg_input_tokens_per_llm_call"] is None
    assert metrics["avg_output_tokens_per_llm_call"] is None
    assert metrics["estimated_inr_per_1000_questions"] == 0


def test_failure_categories_and_missing_provider_usage():
    rows = [
        {"used_llm": True, "input_tokens": 200, "output_tokens": None, "latency_s": 1.0},
        {"used_llm": True, "error": "Timeout", "latency_s": 3.0},
        {"used_llm": False, "error": "KB load error", "latency_s": 0.2},
        {"used_llm": False, "latency_s": 0.2},
    ]

    metrics = evaluation.summarize_results(rows, PRICING)

    assert (metrics["llm_calls"], metrics["skipped_calls"], metrics["failed_calls"]) == (1, 1, 2)
    assert metrics["llm_attempts"] == 2
    assert metrics["missing_input_counts"] == 1 and metrics["missing_output_counts"] == 2
    assert metrics["avg_input_tokens_all"] is None
    assert metrics["avg_output_tokens_per_llm_call"] is None
    assert metrics["estimated_inr_per_1000_questions"] is None
    assert metrics["avg_latency_s"] == pytest.approx(1.1)


def test_missing_output_usage_preserves_available_input_average():
    rows = [{"input_tokens": 100, "output_tokens": None, "latency_s": 0.2}]

    metrics = evaluation.summarize_results(rows, PRICING)

    assert metrics["avg_input_tokens_all"] == metrics["avg_input_tokens_per_llm_call"] == 100
    assert metrics["avg_output_tokens_all"] is None
    assert metrics["estimated_inr_per_1000_questions"] is None


def test_compare_rejects_questions_in_a_different_order():
    baseline = [{"question": "First"}, {"question": "Second"}]

    with pytest.raises(ValueError, match="same order"):
        evaluation.compare_results(baseline, list(reversed(baseline)), PRICING)


def test_run_optimized_checkpoints_utf8_results_before_next_question(tmp_path, monkeypatch):
    questions = tmp_path / "questions.txt"
    questions.write_text("₹?\n\nSecond question?\n", encoding="utf-8")
    output = tmp_path / "results_optimized.json"

    def answer(question):
        if question == "₹?":
            return {"question": question, "answer": "₹100"}
        assert json.loads(output.read_text(encoding="utf-8")) == [{"question": "₹?", "answer": "₹100"}]
        return {"question": question, "error": "Timeout"}

    monkeypatch.setattr(evaluation, "answer", answer)

    results = evaluation.run_optimized(questions, output)

    assert "₹100" in output.read_text(encoding="utf-8")
    assert json.loads(output.read_text(encoding="utf-8")) == results
    assert results[1]["error"] == "Timeout"


def test_compare_cli_writes_report_and_prints_table_without_answering(tmp_path, monkeypatch, capsys):
    baseline = [{"question": "Coffee?", "input_tokens": 1000, "output_tokens": 500, "latency_s": 1}]
    optimized = [{"question": "Coffee?", "used_llm": False, "latency_s": 0.1}]
    for name, rows in (("baseline", baseline), ("optimized", optimized)):
        (tmp_path / f"results_{name}.json").write_text(json.dumps(rows), encoding="utf-8")
    monkeypatch.setattr(evaluation, "PART_B_DIR", tmp_path)
    answer = Mock()
    monkeypatch.setattr(evaluation, "answer", answer)

    assert evaluation.main([
        "compare", "--model", "fixture-model", "--input-usd-per-million", "0.50",
        "--output-usd-per-million", "2.00", "--usd-to-inr", "80", "--pricing-date", "2026-12-14",
    ]) == 0

    report = json.loads((tmp_path / "comparison.json").read_text(encoding="utf-8"))
    assert report == evaluation.compare_results(baseline, optimized, PRICING)
    output = capsys.readouterr().out
    assert all(text in output for text in ("Baseline", "Optimized", "Deterministic / skipped", "120.000"))
    answer.assert_not_called()
