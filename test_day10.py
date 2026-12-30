
from studybuddy.kb import build_index

store = build_index()

question = "How are Large Language Models trained?"

# Test 1: k = 2
print("\n========== SIMILARITY SEARCH: k=2 ==========")

results_2 = store.similarity_search(question, k=2)

for doc in results_2:
    print("\nSource:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:250])


# Test 2: k = 6
print("\n========== SIMILARITY SEARCH: k=6 ==========")

results_6 = store.similarity_search(question, k=6)

for doc in results_6:
    print("\nSource:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:250])


# Test 3: MMR
print("\n========== MMR SEARCH: k=4 ==========")

retriever = store.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 4,
        "fetch_k": 7
    }
)

mmr_results = retriever.invoke(question)

for doc in mmr_results:
    print("\nSource:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:250])
