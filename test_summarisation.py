
from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

# Get LLM
llm = get_llm()

# Summary prompts
map_prompt = ChatPromptTemplate.from_template(
    "Summarise this text for a beginner in 3 bullet points:\n\n{text}"
)

reduce_prompt = ChatPromptTemplate.from_template(
    "Combine these summaries into one clear summary "
    "for a beginner in 5 bullet points:\n\n{text}"
)

stuff_prompt = ChatPromptTemplate.from_template(
    "Summarise the following web page for a beginner "
    "in 5 bullet points:\n\n{text}"
)

# Create chains
map_chain = map_prompt | llm | StrOutputParser()
reduce_chain = reduce_prompt | llm | StrOutputParser()
stuff_chain = stuff_prompt | llm | StrOutputParser()

# Load web page
web_docs = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Large_language_model"
).load()

# Load PDF
pdf_docs = PyPDFLoader("data/ai_overview.pdf").load()

# 1. STUFF SUMMARISATION
print("\n========== STUFF SUMMARY ==========")

web_text = web_docs[0].page_content[:8000]

web_summary = stuff_chain.invoke({"text": web_text})

print(web_summary)

# 2. MAP-REDUCE SUMMARISATION
print("\n========== MAP-REDUCE SUMMARY ==========")

# Split PDF into smaller chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=250,
    chunk_overlap=30
)

pdf_chunks = splitter.split_documents(pdf_docs)

print("Number of PDF chunks:", len(pdf_chunks))

# MAP: Summarise each chunk
chunk_summaries = map_chain.batch([
    {"text": chunk.page_content}
    for chunk in pdf_chunks
])

# REDUCE: Combine the summaries
final_summary = reduce_chain.invoke({
    "text": "\n\n".join(chunk_summaries)
})

print("\nFinal PDF Summary:")
print(final_summary)
