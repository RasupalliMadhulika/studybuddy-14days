
from studybuddy.rag import ask_question

# Five questions that our notes can answer
answerable_questions = [
    "What is Artificial Intelligence?",
    "What is Machine Learning?",
    "What is Deep Learning?",
    "What is Generative AI?",
    "What are the applications of AI?"
]

# Two questions that our notes cannot answer
unanswerable_questions = [
    "Who invented Artificial Intelligence?",
    "In which year was the first AI robot created?"
]

print("=" * 60)
print("STUDYBUDDY DAY 11 - RAG TEST")
print("=" * 60)

print("\nANSWERABLE QUESTIONS")

for i, question in enumerate(answerable_questions, 1):

    print(f"\nTest {i}: {question}")

    answer, sources = ask_question(question)

    print("Answer:", answer)

    print("Sources:")

    for doc in sources:
        print(
            "File:", doc.metadata.get("source"),
            "| Page:", doc.metadata.get("page", "Not available")
        )

print("\n" + "=" * 60)
print("UNANSWERABLE QUESTIONS")
print("=" * 60)

for i, question in enumerate(unanswerable_questions, 1):

    print(f"\nTest {i}: {question}")

    answer, sources = ask_question(question)

    print("Answer:", answer)

    if "I don't know from these notes." in answer:
        print("RESULT: PASSED")
    else:
        print("RESULT: FAILED - Check grounding")

print("\n" + "=" * 60)
print("DAY 11 TESTING COMPLETED")
print("=" * 60)
