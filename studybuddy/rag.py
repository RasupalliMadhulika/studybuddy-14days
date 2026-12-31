
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableParallel,
    RunnablePassthrough,
    RunnableLambda
)

from studybuddy.llm import get_llm
from studybuddy.kb import build_index, get_retriever


# 1. Format retrieved documents with source information
def format_docs(docs):

    formatted_docs = []

    for doc in docs:

        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page")

        # Convert PDF page number from 0-based to 1-based
        if page is not None:
            page = int(page) + 1
        else:
            page = "Not available"

        formatted_docs.append(
            f"[Source: {source} | Page: {page}]\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(formatted_docs)


# 2. RAG prompt
rag_prompt = ChatPromptTemplate.from_messages([

    ("system",
     """You are StudyBuddy, an AI study assistant.

Answer the student's question using ONLY the provided context.

Rules:
1. Do not use outside knowledge.
2. Do not make up information.
3. If the context does not contain the answer,
   respond exactly:
   I don't know from these notes.
4. Keep the answer simple and clear.
5. Mention the source filename and page number
   when the answer is available.
6. If the source has no page number, mention
   that the page is not available.

Context:
{context}
"""),

    ("human", "{question}")

])


# 3. Build RAG chain
def create_rag_chain():

    retriever = get_retriever(k=4)

    answer_chain = (

        RunnableLambda(
            lambda x: {
                "context": format_docs(x["context_docs"]),
                "question": x["question"]
            }
        )

        | rag_prompt
        | get_llm()
        | StrOutputParser()

    )

    chain = (

        RunnableParallel({
            "question": RunnablePassthrough(),
            "context_docs": retriever
        })

        | RunnablePassthrough.assign(
            answer=answer_chain
        )

    )

    return chain


# 4. Create the RAG chain
rag_chain = create_rag_chain()


# 5. Build or access the knowledge base
def create_vector_store():

    return build_index()


# 6. Ask questions and return answers with sources
def ask_question(question):

    result = rag_chain.invoke(question)

    answer = result["answer"]
    sources = result["context_docs"]

    return answer, sources
