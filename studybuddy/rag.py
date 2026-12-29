
from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

from studybuddy.loaders import load_all
from studybuddy.llm import get_llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# 1. Load embedding model
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


# 2. Load and split documents
def load_and_split_documents(folder="data"):
    documents = load_all(folder)

    if not documents:
        raise ValueError("No PDF or TXT documents found in the data folder.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)
    return chunks


# 3. Create and store vector database
def create_vector_store():
    chunks = load_and_split_documents()

    embeddings = get_embeddings()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="data/chroma_db",
        collection_name="studybuddy_notes"
    )

    return vector_store


# 4. Retrieve relevant documents
def get_retriever():
    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name="studybuddy_notes",
        embedding_function=embeddings,
        persist_directory="data/chroma_db"
    )

    return vector_store.as_retriever(
        search_kwargs={"k": 3}
    )


# 5. Ask questions using retrieved context
def ask_question(question):
    retriever = get_retriever()

    relevant_docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content for doc in relevant_docs
    )

    prompt = ChatPromptTemplate.from_template(
        """Answer the question using only the context below.
If the answer is not available, say you don't know based on the documents.

Context:
{context}

Question:
{question}

Answer:"""
    )

    chain = prompt | get_llm() | StrOutputParser()

    answer = chain.invoke({
        "context": context,
        "question": question
    })

    return answer, relevant_docs
