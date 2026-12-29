# Day 09 – Document Chunking and Embeddings

## What I Learned
- Document chunking divides large documents into smaller pieces.
- RecursiveCharacterTextSplitter helps split documents.
- Smaller chunks provide more focused text segments.
- Embeddings convert text into numerical vectors.
- Sentence Transformers generate text embeddings.
- Cosine similarity measures semantic similarity between sentences.

## Practical Implementation
1. Experimented with chunk sizes 300, 1000 and 2000.
2. Loaded 2 documents successfully.
3. Created `studybuddy/kb.py`.
4. Implemented `split_docs()` and `get_embeddings()`.
5. Generated embeddings using `all-MiniLM-L6-v2`.
6. Tested cosine similarity between sentences.

## Results
- Documents loaded: 2
- Chunks with default size 1000: 2
- Embedding dimensions: 384
- Test embedding shape: (2, 384)
- Cosine similarity calculations completed successfully.

## Conclusion
Learned how document chunking, embeddings and cosine similarity work. These concepts are important for building Retrieval-Augmented Generation (RAG) applications.