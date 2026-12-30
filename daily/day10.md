\# Day 10 – Vector Stores and Retrievers



\*\*Date:\*\* 30-12-2026



\## What I learned

\- Learned about vector stores and semantic search.

\- Understood how ChromaDB stores document embeddings.

\- Learned how to persist a vector database locally.

\- Learned about similarity search and MMR retrieval.

\- Understood the purpose of the `k` parameter.



\## Implementation

\- Loaded PDF and TXT documents using LangChain.

\- Split documents into smaller chunks.

\- Generated embeddings using `all-MiniLM-L6-v2`.

\- Stored document chunks in ChromaDB.

\- Implemented `build\_index()` and `get\_retriever()` in `studybuddy/kb.py`.



\## Five semantic search questions



| Question | Result |

|---|---|

| What is Artificial Intelligence? | Relevant AI definition retrieved. |

| How does Machine Learning work? | Relevant ML explanation retrieved. |

| What is Deep Learning? | Relevant Deep Learning explanation retrieved. |

| How are Large Language Models trained? | Relevant LLM training information retrieved. |

| What are the applications of AI? | Relevant AI applications retrieved. |



All five questions returned relevant chunks from the TXT and PDF documents.



\## Retrieval comparison



\- \*\*Similarity Search (k=2):\*\* Returned the two most relevant chunks.

\- \*\*Similarity Search (k=6):\*\* Returned six chunks, including some additional information.

\- \*\*MMR (k=4):\*\* Returned four chunks, balancing relevance and diversity.



\## Key learning



Semantic search finds information based on meaning and context, while keyword search mainly matches exact words.



\*\*Day 10 completed:\*\* Built a persistent ChromaDB vector store and tested semantic retrieval.

