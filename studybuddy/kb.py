
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from studybuddy.loaders import load_all


# 1. Split documents into chunks
def split_docs(documents, chunk_size=300, chunk_overlap=50):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = splitter.split_documents(documents)

    return chunks


# 2. Load embedding model
def get_embeddings():

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


# 3. Build vector database
def build_index(folder="data"):

    store = Chroma(
        collection_name="studybuddy_notes",
        embedding_function=get_embeddings(),
        persist_directory="data/chroma_db"
    )

    # Check whether documents are already stored
    existing_ids = store.get(limit=1)["ids"]

    if not existing_ids:

        documents = load_all(folder)

        if not documents:
            raise ValueError("No documents found!")

        chunks = split_docs(documents)

        store.add_documents(chunks)

        print("Documents added successfully!")

    else:
        print("Existing documents found. Skipping indexing.")

    return store


# 4. Get retriever
def get_retriever(k=4, search_type="similarity"):

    store = build_index()

    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )
