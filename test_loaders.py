
from studybuddy.loaders import load_all
from studybuddy.chains import summarise_chain

documents = load_all("data")

print("Total documents loaded:", len(documents))

for doc in documents:

    print("\nSummarizing:", doc.metadata["source"])

    summary = summarise_chain.invoke({
        "text": doc.page_content
    })

    print("\nSummary:")
    print(summary)

    print("----------------------")
