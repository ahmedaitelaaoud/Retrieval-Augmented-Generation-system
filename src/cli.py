import sys
from pathlib import Path
from src.config import (
    MAX_CHUNK_SIZE,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    SEARCH_OUT_DIR,
    ANSWER_OUT_DIR,
    DEFAULT_LLM_MODEL
)


class RagCLI:
    """CLI exposing the 6 mandatory RAG commands."""

    def _fail(self, message: str) -> None:
        print(f"Error: {message}", file=sys.stderr)
        sys.exit(1)

    def index(
            self,
            max_chunk_size: int = MAX_CHUNK_SIZE,
            raw_data_dir: str = str(RAW_DATA_DIR),
            processed_data_dir: str = str(PROCESSED_DATA_DIR)
    ) -> None:

        if not (1 <= max_chunk_size <= MAX_CHUNK_SIZE):
            self._fail("max_chunk_size must be between 1 and 2000")

        raw_path = Path(raw_data_dir)

        if not raw_path.is_dir():
            self._fail(f"Raw data directory not found: {raw_path}")

        print(
            f"[INDEX] Not implemented yet \n"
            f"(raw={raw_path}, out={processed_data_dir}, "
            f"max_chunk_size={max_chunk_size})"
        )

    def search(
            self,
            query: str,
            k: int = 5,
            processed_data_dir: str = str(PROCESSED_DATA_DIR)
    ) -> None:

        if k < 0:
            self._fail("k must be >= 0")

        if k == 0 or not str(query).strip():
            print("No results (empty query or k=0).")
            return

        print(
            f"[SEARCH] Not implemented yet \n"
            f"(query={query}, k={k}, {processed_data_dir})"
        )

    def search_dataset(
            self,
            dataset_path: str,
            k: int = 10,
            save_directory: str = str(SEARCH_OUT_DIR),
            processed_data_dir: str = str(PROCESSED_DATA_DIR)
    ) -> None:

        if k < 0:
            self._fail("k must be >= 0")

        if not Path(dataset_path).is_file():
            self._fail(f"Dataset file not found: {dataset_path}")

        print(
            f"[SEARCH_DATASET] Not implemented yet \n"
            f"(dataset_path={dataset_path}, k={k}, save_dir={save_directory}, "
            f"processed_data_dir={processed_data_dir})"
        )

    def answer(
            self,
            query: str,
            k: int = 5,
            processed_data_dir: str = str(PROCESSED_DATA_DIR),
            model_name: str = DEFAULT_LLM_MODEL
    ) -> None:

        if k < 0:
            self._fail("k must be >= 0")

        if k == 0 or not str(query).strip():
            print("No results (empty query or k=0).")
            return

        print(
            f"[ANSWER] Not implemented yet \n"
            f"(query={query}, k={k}, processed_data_dir={processed_data_dir}, "
            f"model_name={model_name})"
        )

    def answer_dataset(
            self,
            student_search_results_path: str,
            save_directory: str = str(ANSWER_OUT_DIR),
            model_name: str = DEFAULT_LLM_MODEL
    ) -> None:

        if not Path(student_search_results_path).is_file():
            self._fail(
                f"Student_search_results file not found: "
                f"{student_search_results_path}"
            )

        print(
            f"[ANSWER_DATASET] Not implemented yet \n"
            f"(student_search_results_path={student_search_results_path}, "
            f" save_dir={save_directory}, model_name={model_name})"
        )

    def evaluate(
            self,
            student_search_results_path: str,
            dataset_path: str
    ) -> None:

        if not Path(student_search_results_path).is_file():
            self._fail(
                f"Student_search_results file not found: "
                f"{student_search_results_path}"
            )

        if not Path(dataset_path).is_file():
            self._fail(f"Dataset file not found: {dataset_path}")

        print(
            f"[EVALUATE] Not implemeted yet \n"
            f"(student_search_results_path={student_search_results_path}, "
            f"dataset_path={dataset_path})"
        )
