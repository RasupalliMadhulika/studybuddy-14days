\# Day 11 – Build a RAG Chatbot with Sources



\## What I Learned



\- Understanding Retrieval-Augmented Generation (RAG).

\- Retrieving relevant document chunks using a retriever.

\- Connecting retrieved context with an LLM.

\- Building a RAG chain using LangChain.

\- Displaying source filenames and page numbers.

\- Preventing the chatbot from answering questions outside the available notes.



\## What I Built



I upgraded my StudyBuddy project with an \*\*Ask My Notes\*\* feature.



The chatbot:

\- Retrieves relevant information from PDF and TXT documents.

\- Generates answers using the retrieved context.

\- Displays source filenames and page numbers.

\- Responds with "I don't know from these notes." when the answer is unavailable.



\## Technologies Used



\- Python

\- LangChain

\- ChromaDB

\- Hugging Face Embeddings

\- Streamlit

\- Ollama / LLM



\## Testing



Tested 7 questions:

\- 5 answerable questions.

\- 2 unanswerable questions.



All 7 tests passed.



The chatbot answered questions about Artificial Intelligence, Machine Learning, Deep Learning, Generative AI and AI applications.



For questions outside the documents, it correctly responded that it did not know from the notes.



\## Result



Successfully implemented and tested a RAG chatbot that answers questions from study documents and displays their sources.



\*\*Project:\*\* StudyBuddy v0.2

