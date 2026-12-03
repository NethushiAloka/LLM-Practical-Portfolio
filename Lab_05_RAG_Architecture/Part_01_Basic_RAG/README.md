# Lab 05 – Part 01: Basic RAG Architecture

## 1. Objective

The objective of this laboratory is to develop a document-grounded University AI Assistant using Retrieval-Augmented Generation (RAG), enabling users to upload multiple PDF documents and obtain answers based on their content.

## 2. Technologies and Libraries

- Python 3.12
- Ollama
- Llama 3.2 3B
- Qwen3 Embedding 0.6B
- LangChain
- ChromaDB
- PyMuPDF
- Streamlit

## 3. System Architecture

The application follows a basic RAG architecture consisting of the following stages:

1. PDF document loading and text extraction.
2. Text splitting into manageable chunks.
3. Embedding generation using Qwen3.
4. Vector storage using ChromaDB.
5. Similarity-based retrieval of relevant document chunks.
6. Context-based answer generation using Llama 3.2.
7. Presentation of answers and supporting sources through Streamlit.

## 4. Tasks and Implementation

### Document Ingestion

The `ingest.py` script loads PDF documents, extracts their content and splits the text into chunks of 1,000 characters with an overlap of 200 characters. The chunks are embedded and stored in a persistent ChromaDB collection.

### RAG Pipeline

The `rag_pipeline.py` script retrieves the four most relevant document chunks for each question and provides the retrieved context to the language model.

The prompt instructs the model to answer using the supplied context and acknowledge when the requested information is unavailable.

### Streamlit Application

The `app.py` script provides an interactive interface with the following features:

- Multiple PDF uploads.
- Processing of user-provided documents.
- SHA-256-based duplicate PDF detection.
- Persistent vector storage.
- Interactive question answering.
- Chat history.
- Source filename and page number attribution.
- Error handling.

## 5. Setup and Execution

Create and activate a Python virtual environment:

```powershell
py -3.12 -m venv rag_env
.\rag_env\Scripts\Activate.ps1
```

Install the required dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Install Ollama and download the required models:

```powershell
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
```

Verify model availability:

```powershell
ollama list
```

For command-line document ingestion, create a `documents` directory and place the required PDF documents inside it.

Run the ingestion script:

```powershell
python ingest.py
```

Test the command-line RAG pipeline:

```powershell
python rag_pipeline.py
```

Alternatively, launch the Streamlit application and upload PDF documents directly:

```powershell
streamlit run app.py
```

Run these commands from the Part 01 directory.

## 6. Results and Evidence

The application was tested using university-related PDF documents. The experimental evidence demonstrates the application interface, multiple PDF selection, duplicate detection, question answering and source attribution.

### Application Interface

![Application Interface](screenshots/application-interface.png)

### Multiple PDF Upload

![PDF Upload](screenshots/pdf-upload.png)

### Duplicate Document Detection

![Duplicate Detection](screenshots/duplicate-detection.png)

### Question Answering

![Question Answering](screenshots/question-answer.png)

### Source Attribution

![Source Attribution](screenshots/source-attribution.png)

## 7. Observations and Limitations

- RAG enables a language model to access external document content without modifying its parameters.
- Persistent vector storage allows previously indexed documents to be reused.
- Duplicate detection helps prevent repeated processing of identical uploaded PDFs.
- Source attribution improves the transparency of generated responses.
- Fixed-size chunking may separate related information across different chunks.
- Similarity-based retrieval may not always identify the most relevant supporting information.
- Repeated execution of the standalone ingestion script may introduce duplicate chunks.
- Local model inference may be slower on CPU-based systems.
- Context-based prompting reduces the risk of unsupported answers but does not guarantee factual accuracy.
- A formal quantitative evaluation of generated-answer accuracy was not conducted in Part 01.

The original PDF documents must be supplied by the user if they are not included in the repository.

## 8. Learning Outcomes

Through completing this laboratory, the following knowledge and practical skills were developed:

- Understanding Retrieval-Augmented Generation architecture.
- Configuring local language and embedding models using Ollama.
- Loading and processing multiple PDF documents.
- Implementing text chunking and vector embeddings.
- Using ChromaDB for persistent vector storage and similarity search.
- Developing document-grounded question-answering applications.
- Building interactive applications using Streamlit.
- Understanding source attribution and the limitations of basic retrieval approaches.

## 9. Conclusion

This laboratory implemented a basic RAG-based University AI Assistant capable of processing user-provided PDF documents and generating context-based responses.

The implementation demonstrates the integration of document processing, vector retrieval, local language models and an interactive user interface. It also provides a foundation for investigating advanced retrieval techniques in Part 02.