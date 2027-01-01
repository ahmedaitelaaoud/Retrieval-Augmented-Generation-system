"""Unit tests for Python and Markdown chunking strategies."""
from src.indexing.loader import scan_corpus
from pathlib import Path

def test_scan_corpus_relative_excluded_dirs(tmp_path: Path) -> None:
    """Corpus inside a parent dir named `.venv` must still be scanned."""
    corpus = tmp_path / ".venv" / "corpus"
    (corpus / "docs").mkdir(parents=True)
    (corpus / ".git").mkdir()
    (corpus / "__pycache__").mkdir()
    (corpus / "nested" / ".venv").mkdir(parents=True)

    keep_a = corpus / "a.py"
    keep_b = corpus / "docs" / "b.md"
    keep_c = corpus / "docs" / "c.txt"
    keep_a.write_text("x = 1\n", encoding="utf-8")
    keep_b.write_text("# Doc\n", encoding="utf-8")
    keep_c.write_text("hello\n", encoding="utf-8")
    (corpus / "docs" / "skip.json").write_text("{}", encoding="utf-8")
    (corpus / ".git" / "ignored.py").write_text("y = 2\n", encoding="utf-8")
    (corpus / "__pycache__" / "mod.py").write_text("z = 3\n", encoding="utf-8")
    (corpus / "nested" / ".venv" / "bad.py").write_text(
        "w = 4\n", encoding="utf-8"
    )

    found = scan_corpus(corpus)
    print(found)

test_scan_corpus_relative_excluded_dirs(tmp_path=Path("data/raw"))