"""Unit tests for RAG Pydantic data models."""
import pytest
from pathlib import Path
from pydantic import ValidationError

from src.models import (
    AnsweredQuestion,
    MinimalAnswer,
    MinimalSearchResults,
    MinimalSource,
    RagDataset,
    StudentSearchResults,
    StudentSearchResultsAndAnswer,
    UnansweredQuestion,
)


def test_instantiation_and_inheritance() -> None:
    """Step 1: Verify UUID default_factory and model inheritance."""
    q1 = UnansweredQuestion(question="What is 1337?")
    q2 = UnansweredQuestion(question="What is 42?")

    assert isinstance(q1.question_id, str) and len(q1.question_id) > 0
    assert q1.question_id != q2.question_id

    src = MinimalSource(
        file_path="data/raw/vllm-0.10.1/docs/features/lora.md",
        first_character_index=4695,
        last_character_index=6098,
    )
    answered = AnsweredQuestion(
        question="How does LoRA work in vLLM?",
        sources=[src],
        answer="vLLM supports LoRA adapters via --enable-lora.",
    )
    assert answered.question_id != ""
    assert len(answered.sources) == 1
    assert answered.sources[0].first_character_index < (
        answered.sources[0].last_character_index
    )
    print("[PASS] Step 1: Instantiation & inheritance")


def test_public_datasets() -> UnansweredQuestion:
    """Step 2: Validate all 4 public JSON datasets with RagDataset."""
    paths = [
        "data/datasets/AnsweredQuestions/dataset_code_public.json",
        "data/datasets/AnsweredQuestions/dataset_docs_public.json",
        "data/datasets/UnansweredQuestions/dataset_code_public.json",
        "data/datasets/UnansweredQuestions/dataset_docs_public.json",
    ]
    sample_question: UnansweredQuestion | None = None

    for raw_path in paths:
        path = Path(raw_path)
        with open(path, "r", encoding="utf-8") as f:
            dataset = RagDataset.model_validate_json(f.read())

        assert len(dataset.rag_questions) > 0
        first_q = dataset.rag_questions[0]

        if "AnsweredQuestions" in raw_path:
            assert isinstance(first_q, AnsweredQuestion), (
                f"Expected AnsweredQuestion in {raw_path}, "
                f"got {type(first_q)}"
            )
            for src in first_q.sources:
                assert src.first_character_index < src.last_character_index
                assert src.file_path.startswith("data/raw/vllm-0.10.1/")
        else:
            assert type(first_q) is UnansweredQuestion, (
                f"Expected UnansweredQuestion in {raw_path}, "
                f"got {type(first_q)}"
            )
            sample_question = first_q

        print(
            f"[PASS] Loaded {len(dataset.rag_questions)} items from "
            f"{raw_path} ({type(first_q).__name__})"
        )

    assert sample_question is not None
    return sample_question


def test_output_round_trip(sample_q: UnansweredQuestion) -> None:
    """Step 3: Serialize and reload StudentSearchResults & Answers."""
    fake_src = MinimalSource(
        file_path="data/raw/vllm-0.10.1/docs/serving/openai_server.md",
        first_character_index=0,
        last_character_index=500,
    )

    search_out = StudentSearchResults(
        search_results=[
            MinimalSearchResults(
                question_id=sample_q.question_id,
                question=sample_q.question,
                retrieved_sources=[fake_src],
            )
        ],
        k=5,
    )
    search_json = search_out.model_dump_json(indent=2)
    reloaded_search = StudentSearchResults.model_validate_json(search_json)
    assert reloaded_search == search_out

    answer_out = StudentSearchResultsAndAnswer(
        search_results=[
            MinimalAnswer(
                question_id=sample_q.question_id,
                question=sample_q.question,
                retrieved_sources=[fake_src],
                answer="Sample grounded answer.",
            )
        ],
        k=5,
    )
    answer_json = answer_out.model_dump_json(indent=2)
    reloaded_answer = StudentSearchResultsAndAnswer.model_validate_json(
        answer_json
    )
    assert reloaded_answer == answer_out
    print("[PASS] Step 3: Output JSON serialization & round-trip")


def test_negative_cases() -> None:
    """Step 4: Ensure invalid inputs raise ValidationError."""
    # 1. Missing required field
    try:
        MinimalSource(first_character_index=0, last_character_index=10)  # type: ignore[call-arg]
        assert False, "Expected ValidationError for missing file_path"
    except ValidationError:
        pass

    # 2. Invalid field type
    try:
        StudentSearchResults(search_results=[], k="not_an_int")  # type: ignore[arg-type]
        assert False, "Expected ValidationError for non-int k"
    except ValidationError:
        pass

    # 3. Malformed JSON
    try:
        RagDataset.model_validate_json("{bad json")
        assert False, "Expected ValidationError for malformed JSON"
    except ValidationError:
        pass

    print("[PASS] Step 4: Negative validation checks")


if __name__ == "__main__":
    test_instantiation_and_inheritance()
    sample = test_public_datasets()
    test_output_round_trip(sample)
    test_negative_cases()
    print("\nAll model tests passed!")
