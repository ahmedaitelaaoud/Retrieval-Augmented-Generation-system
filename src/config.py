"""Centralized default configuration for the RAG pipeline."""

from pathlib import Path
from typing import Final


# 1. Default Directories (Path objects, machi strings)
RAW_DATA_DIR: Final[Path] = Path("data/raw")
PROCESSED_DATA_DIR: Final[Path] = Path("data/processed")
SEARCH_OUT_DIR: Final[Path] = Path("data/output/search_results")
ANSWER_OUT_DIR: Final[Path] = Path("data/output/search_results_and_answer")

# 2. Scanner & Chunking Rules
ALLOWED_EXTENSIONS: Final[tuple[str, ...]] = (".py", ".md", ".txt")
IGNORED_DIRS: Final[tuple[str, ...]] = (".git", "__pycache__", ".venv")
MAX_CHUNK_SIZE: Final[int] = 2000
CHUNK_OVERLAP: Final[int] = 200

# 3. BM25 Parameters
BM25_K1: Final[float] = 1.2
BM25_B: Final[float] = 0.75

# 4. Generator & Evaluation Defaults
DEFAULT_LLM_MODEL: Final[str] = "Qwen/Qwen3-0.6B"
MAX_CONTEXT_CHARS: Final[int] = 6000
IOU_THRESHOLD: Final[float] = 0.05
