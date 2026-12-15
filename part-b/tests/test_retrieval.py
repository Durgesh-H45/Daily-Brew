import pytest

from app.retrieval import BM25Retriever


@pytest.fixture(scope="module")
def retriever():
    return BM25Retriever()


@pytest.mark.parametrize(
    ("query", "expected_id"),
    [
        ("HOW do I make cold brew at home?!", "kb-002"),
        ("How should I store my coffee beans after opening the bag?", "kb-001"),
        ("How much caffeine is in half a bottle of cold brew?", "kb-011"),
        ("Cold brew kholne ke baad fridge mein kitne din chalega?", "kb-001"),
        ("Approved refund ka paisa kitne din mein wapas aayega?", "kb-016"),
        ("Ghar pe cold brew kaise banaye?", "kb-002"),
    ],
)
def test_retrieves_expected_entry_first(retriever, query, expected_id):
    assert retriever.retrieve(query)[0].id == expected_id


def test_retrieves_full_bottle_caffeine_entry(retriever):
    entries = retriever.retrieve("How much caffeine is in a 200 ml cold brew bottle?", top_k=2)
    assert "kb-005" in {entry.id for entry in entries}


def test_top_k_limits_results_and_preserves_order(retriever):
    query = "coffee order shipping delivery refund"
    default = retriever.retrieve(query)

    assert len(default) == 3
    assert len({entry.id for entry in default}) == 3
    assert retriever.retrieve(query, top_k=2) == default[:2]
    assert retriever.retrieve(query) == default


@pytest.mark.parametrize(
    "query",
    ["Who won the 2025 IPL final?", "Is Coffee a programming language?", "?!"],
)
def test_off_topic_or_empty_query_returns_no_entries(retriever, query):
    assert retriever.retrieve(query) == []


def test_score_threshold_can_exclude_matches(retriever):
    assert retriever.retrieve("How much caffeine is in the cold brew?", min_score=100) == []


def test_empty_kb_returns_no_entries(tmp_path):
    assert BM25Retriever(tmp_path).retrieve("How do I make cold brew?") == []
