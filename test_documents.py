
from langchain_community.document_loaders import PyPDFLoader, TextLoader

# Load PDF
pdf_loader = PyPDFLoader("data/ai_overview.pdf")
pdf_docs = pdf_loader.load()

# Load text file
text_loader = TextLoader("data/ai_notes.txt", encoding="utf-8")
text_docs = text_loader.load()

# Display results
print("\n--- PDF DOCUMENT ---")
print("Number of PDF pages:", len(pdf_docs))
print("PDF Metadata:", pdf_docs[0].metadata)
print("PDF Content:", pdf_docs[0].page_content[:300])

print("\n--- TEXT DOCUMENT ---")
print("Number of text documents:", len(text_docs))
print("Text Metadata:", text_docs[0].metadata)
print("Text Content:", text_docs[0].page_content[:300])
