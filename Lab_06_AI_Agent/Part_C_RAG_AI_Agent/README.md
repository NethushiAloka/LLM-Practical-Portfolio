# Part C – RAG AI Agent

## 1. Introduction

This part implements an Intelligent University AI Agent by integrating the AI Agent developed in Part B with the existing Retrieval-Augmented Generation (RAG) system.

The agent uses an Ollama Large Language Model (LLM) and provides multiple tools to answer user questions and perform calculations.

## 2. Technologies Used

- Python
- Ollama
- Llama 3.2 (3B)
- Qwen3 Embedding (0.6B)
- LangChain
- ChromaDB
- SQLite
- Retrieval-Augmented Generation (RAG)

## 3. Agent Tools

The AI Agent integrates the following tools:

### 3.1 Calculator Tool

Performs mathematical calculations based on user requests.

### 3.2 Memory Search Tool

Searches previously stored information in the SQLite memory database.

### 3.3 RAG Search Tool

Retrieves relevant information from the University Computing Award Handbook using the existing RAG system and ChromaDB vector database.

## 4. Project Structure

```text
Part_C_RAG_AI_Agent/
│
├── part_c_agent.py
├── README.md
│
└── screenshots/
    ├── C01_Agent_Startup.png
    ├── C02_Calculator_Test.png
    ├── C03_Memory_Search_Test.png
    └── C04_RAG_Search_Test.png
```

## 5. How to Run the Project

Open PowerShell and navigate to the main project directory:

```powershell
cd "C:\Users\NSBMIT\Lab_06_AI_Agent"
```

Run the AI Agent:

```powershell
python -u .\Part_C_RAG_AI_Agent\part_c_agent.py
```

When the agent starts successfully, it displays the available tools and waits for user input.

## 6. Testing

The following tests were performed:

| Test | Description |
|---|---|
| Agent Startup | Verified that the AI Agent starts successfully. |
| Calculator Test | Tested mathematical calculations using the Calculator Tool. |
| Memory Search Test | Tested retrieving stored information from SQLite memory. |
| RAG Search Test | Tested retrieving information from the University Computing Award Handbook. |

## 7. Screenshots

The screenshots folder contains evidence of the following tests:

- C01 – Agent Startup
- C02 – Calculator Tool Test
- C03 – Memory Search Test
- C04 – RAG Search Test

## 8. Conclusion

The Intelligent University AI Agent combines calculation, memory retrieval, and document-based question answering in a single application.

By integrating the existing RAG system with the AI Agent, users can interact with the system through natural language and retrieve relevant information from the University Computing Award Handbook.