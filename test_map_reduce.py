from studybuddy.loaders import load_all
from studybuddy.document import summarize_document

# Load PDF and TXT files
documents = load_all("data")

print("Total documents:", len(documents))

# Summarize PDF using Map-Reduce
for doc in documents:

    if doc.metadata["source"].endswith(".pdf"):

        print("\nPDF File:", doc.metadata["source"])

        summary = summarize_document(doc.page_content)

        print("\nMap-Reduce Summary:")
        print(summary)