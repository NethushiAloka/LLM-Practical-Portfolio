
import streamlit as st
import hashlib
import tempfile

from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
CHROMA_DIR = BASE_DIR / "chroma_db"

COLLECTION_NAME = "university_handbook"


# ==========================================
# 2. STREAMLIT PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="University AI Assistant",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 University AI Assistant")

st.caption(
    "Ask questions from your uploaded university documents"
)


# ==========================================
# 3. LOAD AI MODELS
# ==========================================

@st.cache_resource
def get_models():

    embeddings = OllamaEmbeddings(
        model="qwen3-embedding:0.6b"
    )

    llm = ChatOllama(
        model="llama3.2:3b",
        temperature=0
    )

    return embeddings, llm


embeddings, llm = get_models()


# ==========================================
# 4. CONNECT TO CHROMADB
# ==========================================

def get_vector_store():

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )


# ==========================================
# 5. CALCULATE PDF HASH
# ==========================================

def calculate_file_hash(file_bytes):

    return hashlib.sha256(file_bytes).hexdigest()


# ==========================================
# 6. CHECK DUPLICATE DOCUMENTS
# ==========================================

def is_duplicate_pdf(vector_store, file_hash, filename):

    # Check using file hash

    existing_hash = vector_store.get(
        where={"file_hash": file_hash},
        limit=1
    )

    if existing_hash["ids"]:
        return True

    # Check old documents that were ingested
    # before hash-based duplicate detection.

    existing_legacy = vector_store.get(
        where={"source": filename},
        limit=1
    )

    if existing_legacy["ids"]:
        return True

    return False


# ==========================================
# 7. PROCESS PDF DOCUMENTS
# ==========================================

def process_pdfs(uploaded_files):

    vector_store = get_vector_store()

    processed_count = 0
    skipped_count = 0
    total_chunks = 0

    # Prevent duplicate files in the same upload batch

    seen_hashes = set()

    for uploaded_file in uploaded_files:

        file_bytes = uploaded_file.getvalue()

        file_hash = calculate_file_hash(file_bytes)

        # Check duplicate files in current batch

        if file_hash in seen_hashes:

            skipped_count += 1
            continue

        seen_hashes.add(file_hash)

        # Check existing ChromaDB documents

        if is_duplicate_pdf(
            vector_store,
            file_hash,
            uploaded_file.name
        ):

            skipped_count += 1
            continue

        # Save uploaded PDF temporarily

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(file_bytes)

            temp_path = temp_file.name

        try:

            # Load PDF

            loader = PyMuPDFLoader(temp_path)

            pages = loader.load()

            if not pages:
                continue

            # Add document metadata

            for page in pages:

                page.metadata["source"] = uploaded_file.name

                page.metadata["file_hash"] = file_hash

            # Split text into chunks

            splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )

            chunks = splitter.split_documents(pages)

            # Store chunks in ChromaDB

            if chunks:

                vector_store.add_documents(chunks)

                total_chunks += len(chunks)

                processed_count += 1

        finally:

            Path(temp_path).unlink(missing_ok=True)

    return processed_count, skipped_count, total_chunks


# ==========================================
# 8. QUESTION ANSWERING WITH SOURCES
# ==========================================

def ask_question(question):

    vector_store = get_vector_store()

    # Retrieve relevant chunks

    results = vector_store.similarity_search(
        question,
        k=4
    )

    if not results:

        return "No relevant information found.", []

    context_parts = []

    sources = []

    # Extract context and source details

    for doc in results:

        context_parts.append(doc.page_content)

        source = doc.metadata.get(
            "source",
            "Unknown PDF"
        )

        page = doc.metadata.get(
            "page",
            0
        ) + 1

        source_info = {
            "file": source,
            "page": page
        }

        if source_info not in sources:

            sources.append(source_info)

    context = "\n\n".join(context_parts)

    # Create prompt

    prompt = ChatPromptTemplate.from_template("""
    You are a helpful University AI Assistant.

    Answer using only the provided document context.

    Do not invent information.

    If the answer is not available in the context,
    clearly say that the information was not found
    in the uploaded documents.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """)

    messages = prompt.format_messages(
        context=context,
        question=question
    )

    # Generate answer

    response = llm.invoke(messages)

    return response.content, sources


# ==========================================
# 9. PDF UPLOAD INTERFACE
# ==========================================

st.subheader("📄 Upload Documents")

uploaded_files = st.file_uploader(
    "Upload PDF Documents",
    type=["pdf"],
    accept_multiple_files=True
)


# ==========================================
# 10. PROCESS DOCUMENTS BUTTON
# ==========================================

if st.button("Process Documents"):

    if uploaded_files:

        with st.spinner("Processing PDF documents..."):

            try:

                processed, skipped, total_chunks = process_pdfs(
                    uploaded_files
                )

                st.success(
                    f"Successfully processed: {processed} PDF(s)"
                )

                st.info(
                    f"Total chunks created: {total_chunks}"
                )

                if skipped > 0:

                    st.warning(
                        f"Skipped duplicate PDFs: {skipped}"
                    )

                if processed == 0 and skipped == 0:

                    st.warning(
                        "No document chunks were created."
                    )

            except Exception as error:

                st.error(
                    f"Document processing failed: {error}"
                )

    else:

        st.warning(
            "Please upload at least one PDF document."
        )


# ==========================================
# 11. INITIALIZE CHAT HISTORY
# ==========================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ==========================================
# 12. DISPLAY CHAT HISTORY
# ==========================================

st.divider()

st.subheader("💬 Chat with Your Documents")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        # Display source information

        if message["role"] == "assistant":

            sources = message.get("sources", [])

            if sources:

                with st.expander("📚 Sources"):

                    for source in sources:

                        st.write(
                            f"📄 {source['file']} "
                            f"- Page {source['page']}"
                        )


# ==========================================
# 13. CHAT INPUT
# ==========================================

question = st.chat_input(
    "Ask your university question..."
)


# ==========================================
# 14. GENERATE AI ANSWER
# ==========================================

if question:

    # Save user question

    st.session_state.messages.append({

        "role": "user",

        "content": question

    })

    # Display user message

    with st.chat_message("user"):

        st.markdown(question)

    # Generate assistant response

    with st.chat_message("assistant"):

        with st.spinner("Searching documents..."):

            try:

                answer, sources = ask_question(question)

                st.markdown(answer)

                # Display sources

                if sources:

                    with st.expander("📚 Sources"):

                        for source in sources:

                            st.write(
                                f"📄 {source['file']} "
                                f"- Page {source['page']}"
                            )

            except Exception as error:

                answer = f"An error occurred: {error}"

                sources = []

                st.error(answer)

    # Save assistant response

    st.session_state.messages.append({

        "role": "assistant",

        "content": answer,

        "sources": sources

    })
