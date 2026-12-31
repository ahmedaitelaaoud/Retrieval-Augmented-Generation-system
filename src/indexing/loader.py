"""Corpus file discovery yielding verbatim project-relative paths."""
from pathlib import Path
from src.config import ALLOWED_EXTENSIONS, IGNORED_DIRS


def scan_corpus(
    raw_data_dir: Path,
    allowed_extensions: tuple[str, ...] = ALLOWED_EXTENSIONS,
    ignored_dirs: tuple[str, ...] = IGNORED_DIRS
) -> list[Path]:

    if not raw_data_dir.exists():
        raise FileNotFoundError(
            f"raw directory not found {raw_data_dir}"
        )
    if not raw_data_dir.is_dir():
        raise NotADirectoryError(
            f"raw directory not a folder {raw_data_dir}"
        )

    files: list[Path] = []

    for path in sorted(
        raw_data_dir.rglob("*"),
        key=lambda p: p.relative_to(raw_data_dir).as_posix(),
    ):
        if not path.is_file():
            continue
        
        real_parts| = path.relative_to(raw_data_dir).parent.parts

        if any(part in IGNORED_DIRS for part in real_parts):
            continue
        
        if path.suffix.lower() not in allowed_extensions:
            continue

        files.append(path)

    return files
