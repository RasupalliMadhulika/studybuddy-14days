
from studybuddy.rag import create_vector_store, ask_question

print("Building StudyBuddy knowledge base...")

create_vector_store()

print("\nKnowledge base ready!")

question = "What is Artificial Intelligence?"

print("\nQuestion:", question)

answer, sources = ask_question(question)

print("\nStudyBuddy Answer:")
print(answer)

print("\nRetrieved Sources:")

for doc in sources:
    print("-", doc.metadata.get("source", "Unknown source"))
