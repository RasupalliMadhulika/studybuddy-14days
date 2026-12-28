
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_all(folder):

    documents = []

    folder_path = Path(folder)

    for file in folder_path.iterdir():

        if file.suffix.lower() == ".pdf":

            loader = PyPDFLoader(str(file))
            documents.extend(loader.load())

        elif file.suffix.lower() == ".txt":

            loader = TextLoader(str(file), encoding="utf-8")
            documents.extend(loader.load())

    return documents
