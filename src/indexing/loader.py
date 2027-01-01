"""Corpus file discovery yielding verbatim project-relative paths."""
from pathlib import Path
from src.config import ALLOWED_EXTENSIONS, IGNORED_DIRS


def scan_corpus(
    raw_data_dir: Path,
    allowed_extensions: tuple[str, ...] = ALLOWED_EXTENSIONS,
    ignored_dirs: tuple[str, ...] = IGNORED_DIRS,
) -> list[Path]:

    # 1. validate
    # 2. find + sort
    # 3. keep only files
    # 4. skip ignored folders
    # 5. filter by type

    if not raw_data_dir.exists():
        raise FileNotFoundError(f"{raw_data_dir} not found.")

    if not raw_data_dir.is_dir():
        raise NotADirectoryError(f"{raw_data_dir} is not a directory.")

    files = []

    for path in sorted(raw_data_dir.rglob("*")):

        if not path.is_file():
            continue

        real_parts = path.relative_to(raw_data_dir).parent.parts

        if any(part in ignored_dirs for part in real_parts):
            continue

        if not path.suffix.lower() in allowed_extensions:
            continue

        files.append(path)

    return files
