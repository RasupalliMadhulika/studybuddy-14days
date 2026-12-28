from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet
# Get the LLM
llm = get_llm()
# STEP 1: Explain Prompt

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])
# Create Explain Chain
explain_chain = explain_prompt | llm | StrOutputParser()
# STEP 2: Study Prompt

points_prompt = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points:\n\n{text}"
)
# Create Study Chain

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)

# DAY 8: Document Summarization Chain

summarise_prompt = ChatPromptTemplate.from_template(
    """
    Summarise the following study material in simple English.

    Include:
    - Important headings
    - Key concepts
    - Important definitions
    - Main points

    Study material:
    {text}
    """
)

summarise_chain = (
    summarise_prompt
    | llm
    | StrOutputParser()
)



# DAY 5: Flashcard Generation

def make_flashcards(topic):

    card_maker = get_llm().with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner-friendly flashcards about {topic}. "
        "Each flashcard must have a short question and a one-line answer."
    )

    return result
# DAY 5: Quiz Generation

def make_quiz(topic):

    quiz_maker = get_llm().with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"""
        Create exactly 3 beginner-friendly quiz questions about {topic}.

        Each question must contain:
        - One question
        - Exactly 4 answer options
        - Correct answer index between 0 and 3

        Make sure the correct index matches the correct answer.
        """
    )

    # Validate quiz answers
    for question in result.questions:

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index!")

        if len(question.options) != 4:
            raise ValueError("Each question must have 4 options!")

    return result
# Test Explain Chain

if __name__ == "__main__":

    result = explain_chain.invoke({
        "level": "school",
        "topic": "Artificial Intelligence"
    })

    print("\n--- EXPLAIN CHAIN ---")
    print(result)
    print("\n--- STUDY CHAIN (BATCH) ---")

    topics = [
        {"level": "college", "topic": "Tokens"},
        {"level": "college", "topic": "Temperature"},
        {"level": "college", "topic": "Context Window"}
    ]

    results = study_chain.batch(topics)

    for result in results:
        print(result)
        print("-------------------")