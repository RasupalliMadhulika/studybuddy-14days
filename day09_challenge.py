
from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all

# Load study documents
documents = load_all("data")

print("Total documents loaded:", len(documents))

# Compare three chunk sizes
for size in [300, 1000, 2000]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    print("\n" + "=" * 50)
    print("CHUNK SIZE:", size)
    print("TOTAL CHUNKS:", len(chunks))

    if chunks:
        print("\nFirst chunk:")
        print(chunks[0].page_content[:300])

        print("\nLast 100 characters of first chunk:")
        print(chunks[0].page_content[-100:])

        print("\nChecking chunk boundaries:")

        for i in range(len(chunks) - 1):
            print(f"\nChunk {i + 1} ends:")
            print(chunks[i].page_content[-80:])

            print(f"Chunk {i + 2} starts:")
            print(chunks[i + 1].page_content[:80])
import numpy as np
from langchain_huggingface import HuggingFaceEmbeddings

# Load embedding model
emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Six sentences
sentences = [
    "Artificial Intelligence helps machines perform intelligent tasks.",
    "Machine Learning allows computers to learn from data.",
    "Deep Learning uses neural networks.",
    "I love eating pizza.",
    "The weather is sunny today.",
    "Cricket is a popular sport."
]

# Generate embeddings
vectors = emb.embed_documents(sentences)

print("\nEmbedding completed!")
print("Total embeddings:", len(vectors))
print("Numbers in each embedding:", len(vectors[0]))

# Calculate cosine similarity

def cosine(x, y):
    return np.dot(x, y) / (
        np.linalg.norm(x) * np.linalg.norm(y)
    )

print("\n========== COSINE SIMILARITY SCORES ==========")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):

        score = cosine(vectors[i], vectors[j])

        print(
            f"Sentence {i + 1} vs Sentence {j + 1}: "
            f"{score:.4f}"
        )
