
from langchain_community.document_loaders import WebBaseLoader
from studybuddy.chains import summarise_chain

# Load a web page
url = "https://en.wikipedia.org/wiki/Large_language_model"

loader = WebBaseLoader(url)
web_docs = loader.load()

# Display results
print("Number of web documents:", len(web_docs))

print("\nWeb Metadata:")
print(web_docs[0].metadata)

print("\nWeb Page Content:")
print(web_docs[0].page_content[:1000])
# Summarise the web page using Stuff method

summary = summarise_chain.invoke({
    "text": web_docs[0].page_content
})

print("\nWeb Page Summary:")
print(summary)