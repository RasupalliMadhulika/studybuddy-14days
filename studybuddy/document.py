
from pypdf import PdfReader
from studybuddy.llm import get_llm
from langchain_core.messages import HumanMessage, SystemMessage


def read_document(uploaded_file):

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):

        pdf_reader = PdfReader(uploaded_file)

        text = ""

        for page in pdf_reader.pages:
            text += page.extract_text() or ""

        return text

    elif file_name.endswith(".txt"):

        text = uploaded_file.read().decode("utf-8")

        return text

    else:
        raise ValueError("Only PDF and TXT files are supported.")


def summarize_document(document_text):

    llm = get_llm()

    chunk_size = 6000

    summaries = []

    # Divide document into smaller parts
    for i in range(0, len(document_text), chunk_size):

        chunk = document_text[i:i + chunk_size]

        messages = [
            SystemMessage(content="""
            You are a helpful study assistant.
            Summarize the given study material in simple English.
            Include important headings, definitions and key points.
            """),

            HumanMessage(content=f"Summarize this part:\n\n{chunk}")
        ]

        response = llm.invoke(messages)

        summaries.append(response.content)

    # Combine all small summaries
    final_messages = [
        SystemMessage(content="""
        You are a helpful study assistant.
        Combine the following summaries into one clear,
        well-organized summary in simple English.
        Avoid repeating points.
        """),

        HumanMessage(content="\n\n".join(summaries))
    ]

    final_response = llm.invoke(final_messages)

    return final_response.content
