"""Compare English decisions with and without multilingual routing."""
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from spellchecker.evaluation import compute_metrics, load_rows, run_system
from spellchecker.factory import build_engine, build_lexicon


def compare(before, after):
    if len(before) != len(after):
        raise ValueError("Token counts differ across models")
    for a, b in zip(before, after):
        if (a.row_id, a.position, a.original, a.expected) != (
                b.row_id, b.position, b.original, b.expected):
            raise ValueError(f"Cannot align {a.row_id} at {a.position}")
        if a.correct != b.correct:
            change = "gain" if b.correct else "loss"
        elif a.output != b.output:
            change = "different error"
        elif a.flagged != b.flagged:
            change = "detection only"
        else:
            change = "unchanged"
        yield dict(id=a.row_id, category=a.category, sentence=a.sentence,
                   word_index=a.position + 1, original=a.original, expected=a.expected,
                   english=a.output, multilingual=b.output, change=change,
                   before_status=a.status, after_status=b.status, language=b.language,
                   top_candidate=b.candidate_words[0] if b.candidate_words else "")


def main():
    rows = load_rows(ROOT / "data/english_eval.csv")
    lexicon = build_lexicon()
    runs = [run_system(build_engine(lexicon, multilingual=m), rows) for m in (False, True)]
    records = list(compare(*runs))
    path = ROOT / "results/english_regression_audit.csv"
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    for outcomes in runs:
        print(compute_metrics(outcomes))
    print(len(rows), "sentences", Counter(r["change"] for r in records))
    for record in records:
        if record["change"] != "unchanged":
            print(*(v for k, v in record.items() if k != "sentence"))


if __name__ == "__main__":
    main()
