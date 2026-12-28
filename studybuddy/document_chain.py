
from io import BytesIO

from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm


def summarize_pdf(pdf_bytes):

    # Read uploaded PDF
    reader = PdfReader(BytesIO(pdf_bytes))

    # Extract text from all pages
    text = "\n\n".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    if not text.strip():
        raise ValueError(
            "No readable text found in this PDF."
        )

    # Split text into smaller parts
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=2500,
        chunk_overlap=200
    )

    chunks = splitter.split_text(text)

    # Get LLM
    llm = get_llm()

    # Create prompts
    map_prompt = ChatPromptTemplate.from_template(
        "Summarise this text for a beginner in 3 bullet points:\n\n{text}"
    )

    reduce_prompt = ChatPromptTemplate.from_template(
        "Combine these summaries into one clear "
        "beginner-friendly summary in 5 bullet points:\n\n{text}"
    )

    # Create chains
    map_chain = map_prompt | llm | StrOutputParser()
    reduce_chain = reduce_prompt | llm | StrOutputParser()

    # Summarise each chunk
    summaries = map_chain.batch([
        {"text": chunk} for chunk in chunks
    ])

    # Combine summaries
    if len(summaries) == 1:
        return summaries[0]

    final_summary = reduce_chain.invoke({
        "text": "\n\n".join(summaries)
    })

    return final_summary
