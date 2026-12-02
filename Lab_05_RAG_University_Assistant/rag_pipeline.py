
from pathlib import Path

from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate


BASE_DIR = Path(__file__).resolve().parent
CHROMA_DIR = BASE_DIR / "chroma_db"

COLLECTION_NAME = "university_handbook"

# Embedding model
embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

# Connect to ChromaDB
vector_store = Chroma(
    collection_name=COLLECTION_NAME,
    embedding_function=embeddings,
    persist_directory=str(CHROMA_DIR)
)

# LLM model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Prompt template
prompt = ChatPromptTemplate.from_template("""
You are a helpful University AI Assistant.

Answer the question using only the provided context.

If the answer is not available in the context,
clearly say that the information was not found
in the uploaded documents.

Context:
{context}

Question:
{question}

Answer:
""")



def ask_question(question):

    results = vector_store.similarity_search(
        question,
        k=4
    )

    if not results:
        return "No relevant information found."

    context_parts = []
    sources = []

    for document in results:

        context_parts.append(document.page_content)

        source = document.metadata.get("source", "Unknown PDF")

        # PyMuPDFLoader page numbers start from 0
        page = document.metadata.get("page", 0) + 1

        source_info = f"{source} - Page {page}"

        if source_info not in sources:
            sources.append(source_info)

    context = "\n\n".join(context_parts)

    messages = prompt.format_messages(
        context=context,
        question=question
    )

    response = llm.invoke(messages)

    answer = response.content

    source_text = "\n".join(
        f"- {source}" for source in sources
    )

    return f"{answer}\n\nSources:\n{source_text}"


if __name__ == "__main__":

    print("\nUniversity AI Assistant")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("Ask a university question: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question.strip():
            continue

        answer = ask_question(question)

        print("\nAnswer:")
        print(answer)

        print("\n" + "-" * 60)

