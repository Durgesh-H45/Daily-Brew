import re
from dataclasses import dataclass
from pathlib import Path

from rank_bm25 import BM25Okapi

from .config import MIN_SCORE, PART_B_DIR, TOP_K


WORDS = re.compile(r"[^\W_]+")
STOP_WORDS = frozenset(
    "a an and are at be can could did do does for from had has have how i in is it "
    "me my of on or s should t than that the their this to was were what when where "
    "which who will with would you your baad hai hain ka kaha kahan kaise ke ki "
    "kitne kitni mein mera meri pe se tak".split()
)
WORD_MAP = {
    "banaye": "make",
    "banao": "make",
    "bottles": "bottle",
    "chalega": "last",
    "days": "day",
    "din": "day",
    "fridge": "refrigerated",
    "ghar": "home",
    "kharab": "spoiled",
    "kholne": "opened",
    "lasts": "last",
    "open": "opened",
    "opening": "opened",
    "orders": "order",
    "paisa": "refund",
    "refunds": "refund",
    "refrigeration": "refrigerated",
    "ships": "shipping",
    "track": "tracking",
    "wapas": "refund",
}


def normalize(text: str) -> list[str]:
    words = WORDS.findall(text.casefold())
    return [WORD_MAP.get(word, word) for word in words if word not in STOP_WORDS]


@dataclass(frozen=True)
class KBEntry:
    id: str
    topic: str
    keywords: tuple[str, ...]
    text: str


def load_kb(kb_dir: Path = PART_B_DIR / "kb") -> list[KBEntry]:
    entries = []
    seen_ids = set()
    required = {"id", "topic", "keywords", "text"}
    for path in sorted(kb_dir.glob("*.txt")):
        fields = {}
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            name, separator, value = line.partition(":")
            if not separator or name not in required or name in fields or not value.strip():
                raise ValueError(f"Invalid KB field in {path}: {name!r}")
            fields[name] = value.strip()

        if fields.keys() != required:
            missing = ", ".join(sorted(required - fields.keys()))
            raise ValueError(f"Missing KB fields in {path}: {missing}")
        entry_id = fields["id"]
        if entry_id in seen_ids:
            raise ValueError(f"Duplicate KB entry ID in {path}: {entry_id}")
        seen_ids.add(entry_id)
        keywords = tuple(keyword.strip() for keyword in fields["keywords"].split(","))
        if not all(keywords):
            raise ValueError(f"Empty KB keyword in {path}")
        entries.append(KBEntry(entry_id, fields["topic"], keywords, fields["text"]))
    return entries


class BM25Retriever:
    def __init__(self, kb_dir: Path = PART_B_DIR / "kb"):
        self.entries = load_kb(kb_dir)
        corpus = [
            normalize(" ".join((entry.topic, *entry.keywords, entry.text)))
            for entry in self.entries
        ]
        self.index = BM25Okapi(corpus) if any(corpus) else None

    def retrieve(
        self, query: str, *, top_k: int = TOP_K, min_score: float = MIN_SCORE
    ) -> list[KBEntry]:
        if top_k not in (2, 3):
            raise ValueError("top_k must be 2 or 3")
        tokens = list(dict.fromkeys(normalize(query)))
        if not tokens or self.index is None:
            return []

        ranked = sorted(
            zip(self.index.get_scores(tokens), self.entries),
            key=lambda match: (-match[0], match[1].id),
        )
        return [entry for score, entry in ranked[:top_k] if score > min_score]
