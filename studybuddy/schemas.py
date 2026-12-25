
from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]


class QuizQuestion(BaseModel):
    question: str = Field(
        description="A multiple-choice question"
    )

    options: list[str] = Field(
        description="Four answer options",
        min_length=4,
        max_length=4
    )

    correct_index: int = Field(
        description="Index of correct answer from 0 to 3",
        ge=0,
        le=3
    )


class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion]
