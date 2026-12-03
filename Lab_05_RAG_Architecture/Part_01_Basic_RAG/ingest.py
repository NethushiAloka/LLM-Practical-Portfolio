
from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


# Project paths
BASE_DIR = Path(__file__).resolve().parent
DOCUMENTS_DIR = BASE_DIR / "documents"
CHROMA_DIR = BASE_DIR / "chroma_db"

COLLECTION_NAME = "university_handbook"


def load_pdf_documents():
    documents = []

    pdf_files = list(DOCUMENTS_DIR.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError("No PDF files found in documents folder.")

    for pdf_file in pdf_files:
        print(f"Loading: {pdf_file.name}")

        loader = PyMuPDFLoader(str(pdf_file))
        pages = loader.load()

        for page in pages:
            page.metadata["source"] = pdf_file.name

        documents.extend(pages)

    print(f"Total pages loaded: {len(documents)}")

    return documents


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    print(f"Total chunks created: {len(chunks)}")

    return chunks


def create_vector_database(chunks):
    embeddings = OllamaEmbeddings(
        model="qwen3-embedding:0.6b"
    )

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )

    vector_store.add_documents(chunks)

    print("Documents successfully stored in ChromaDB!")


def get_vectorstore():
    """
    Connect to the existing persistent ChromaDB collection.

    This function allows other modules, including the Part 02
    multilingual RAG system, to reuse the vector database.
    """

    embeddings = OllamaEmbeddings(
        model="qwen3-embedding:0.6b"
    )

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )


def main():
    print("Starting PDF ingestion...")

    documents = load_pdf_documents()

    chunks = split_documents(documents)

    create_vector_database(chunks)

    print("PDF ingestion completed successfully!")


if __name__ == "__main__":
    main()
