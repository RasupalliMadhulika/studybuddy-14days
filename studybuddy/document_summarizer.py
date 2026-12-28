
from pathlib import Path
from pypdf import PdfReader
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm


def load_document(file_path):
    path = Path(file_path)

    if path.suffix.lower() == ".pdf":
        reader = PdfReader(str(path))
        text = "\n".join(
            page.extract_text() or "" for page in reader.pages
        )

    elif path.suffix.lower() == ".txt":
        text = path.read_text(encoding="utf-8")

    else:
        raise ValueError("Only PDF and TXT files are supported.")

    if not text.strip():
        raise ValueError("The document contains no readable text.")

    return text


def summarize_document(file_path):
    document_text = load_document(file_path)

    prompt = ChatPromptTemplate.from_template(
        """Summarize the following document in simple English.

        Include:
        1. Main topic
        2. Important points
        3. Key takeaways

        Document:
        {document}
        """
    )

    llm = get_llm()

    chain = prompt | llm | StrOutputParser()

    summary = chain.invoke({"document": document_text})

    return summary


if __name__ == "__main__":
    file_path = "data/ai_notes.txt"

    result = summarize_document(file_path)

    print("\nDOCUMENT SUMMARY\n")
    print(result)
