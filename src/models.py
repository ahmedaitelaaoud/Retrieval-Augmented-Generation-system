from pydantic import BaseModel, Field
import uuid


class MinimalSource(BaseModel):
    """Represents a character span within a source document.

    Attributes:
        file_path: Path to the source file.
        first_character_index: Starting character index of the span.
        last_character_index: Ending character index of the span.
    """

    file_path: str
    first_character_index: int
    last_character_index: int


class UnansweredQuestion(BaseModel):
    """Represents a question without an answer yet.

    Attributes:
        question_id: Unique identifier for the question (UUID4 by default).
        question: The text of the question.
    """

    question_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    question: str


class AnsweredQuestion(UnansweredQuestion):
    """Represents a question paired with its ground-truth answer and sources.

    Attributes:
        sources: List of source spans supporting the answer.
        answer: The reference answer text.
    """

    sources: list[MinimalSource]
    answer: str


class RagDataset(BaseModel):
    """Collection of answered and unanswered questions for a RAG dataset.

    Attributes:
        rag_questions: List of questions in the dataset.
    """

    rag_questions: list[AnsweredQuestion | UnansweredQuestion]


class MinimalSearchResults(BaseModel):
    """Represents the retrieved source spans for a single question.

    Attributes:
        question_id: Unique identifier of the queried question.
        question: The text of the queried question.
        retrieved_sources: List of source spans returned by retrieval.
    """

    question_id: str
    question: str
    retrieved_sources: list[MinimalSource]


class MinimalAnswer(MinimalSearchResults):
    """Represents retrieved sources along with a generated answer for a question.

    Attributes:
        answer: The generated answer text.
    """

    answer: str


class StudentSearchResults(BaseModel):
    """Container for top-k retrieval results across a set of questions.

    Attributes:
        search_results: Retrieval results for each question.
        k: Number of top sources retrieved per question.
    """

    search_results: list[MinimalSearchResults]
    k: int


class StudentSearchResultsAndAnswer(BaseModel):
    """Container for top-k retrieval results and generated answers across questions.

    Attributes:
        search_results: Retrieval results with generated answers for each question.
        k: Number of top sources retrieved per question.
    """

    search_results: list[MinimalAnswer]
    k: int
