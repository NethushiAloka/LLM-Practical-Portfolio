

\# 🎓 University AI Assistant – RAG System



\## 📌 Project Overview



This project implements a Retrieval-Augmented Generation (RAG) based University AI Assistant.



Users can upload PDF documents and ask questions based on the information contained in those documents.



The system retrieves relevant document chunks from ChromaDB and uses a local Large Language Model (LLM) through Ollama to generate answers.



\## 🚀 Technologies Used



\- Python 3.12

\- Ollama

\- Llama 3.2 (3B)

\- Qwen3 Embedding (0.6B)

\- LangChain

\- ChromaDB

\- Streamlit

\- PyMuPDF



\## ✨ Main Features



\- PDF document upload

\- Multiple PDF processing

\- Text extraction from PDF files

\- Text chunking

\- Embedding generation

\- Vector storage using ChromaDB

\- Semantic similarity search

\- AI-powered question answering

\- Source PDF identification

\- Page number attribution

\- Duplicate PDF detection

\- Chat history



\## 🏗️ System Architecture



1\. User uploads PDF documents.

2\. PyMuPDF extracts text from PDFs.

3\. RecursiveCharacterTextSplitter divides text into chunks.

4\. Qwen3 Embedding generates vector embeddings.

5\. ChromaDB stores document chunks and embeddings.

6\. User submits a question.

7\. ChromaDB retrieves relevant chunks.

8\. Llama 3.2 generates an answer using retrieved context.

9\. The application displays the answer and source information.



\## 📁 Project Structure



```text

RAG-University-Assistant/

│

├── app.py

├── ingest.py

├── rag\_pipeline.py

├── requirements.txt

├── README.md

├── .gitignore

│

└── screenshots/

```



\## ⚙️ Installation and Setup



\### 1. Clone Repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd RAG-University-Assistant

```



\### 2. Create Virtual Environment



```bash

py -3.12 -m venv rag\_env

```



\### 3. Activate Environment



Windows PowerShell:



```powershell

.\\rag\_env\\Scripts\\Activate.ps1

```



\### 4. Install Dependencies



```bash

pip install -r requirements.txt

```



\### 5. Install Ollama Models



```bash

ollama pull llama3.2:3b

ollama pull qwen3-embedding:0.6b

```



\### 6. Run Application



```bash

streamlit run app.py

```



\## 🧪 Testing



The application was tested using PDF documents.



Test cases include:



\- Uploading PDF documents.

\- Processing multiple PDFs.

\- Asking questions about uploaded documents.

\- Retrieving relevant information.

\- Displaying source filenames.

\- Displaying source page numbers.

\- Detecting duplicate PDF uploads.



\## 🔒 Security Note



Do not upload confidential documents, passwords, credentials, API keys, or private information to a public repository.



\## 👨‍💻 Author



University Practical Project



\## 📄 License



For educational purposes.



