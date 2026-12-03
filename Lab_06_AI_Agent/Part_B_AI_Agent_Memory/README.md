# Part B – Give Your AI Agent Memory

## 1. Laboratory Session

- **Module:** PUSL 3205 – Large Language Models and Generative AI
- **Laboratory:** Lab Sheet 06
- **Practical:** Building a Tool-Using AI Agent with Ollama
- **Part:** Part B – Give Your AI Agent Memory

---

## 2. Objective

The objective of this practical activity is to develop an intelligent AI agent with memory capabilities using Ollama, LangChain, and SQLite.

The AI agent is designed to remember previously shared user information, retrieve stored information when required, and perform mathematical calculations using external tools.

The system uses SQLite for long-term memory storage and LangChain tools to provide additional functionality to the AI agent.

---

## 3. Tasks and Implementation

### 3.1 SQLite Database Creation

Created an SQLite database named `memory.db` to store user information.

A database table named `memories` was created with the following fields:

| Field | Description |
|---|---|
| id | Unique memory ID |
| information | Stores user information |
| created_at | Stores the date and time |

Python's built-in `sqlite3` library was used to create and manage the database.

### 3.2 Memory Storage

Implemented a memory storage function to save user information into the SQLite database.

Example:

**User Input:**
```text
My name is Alex
```

**System Output:**
```text
[MEMORY] Information saved successfully!
```

The user's information was successfully stored in the SQLite database.

### 3.3 Memory Search Tool

Developed a Memory Search Tool using LangChain.

The tool retrieves previously stored user information from the SQLite database.

**Test Example:**

User:
```text
What is my name?
```

Agent:
```text
Your name is Alex.
```

The AI agent successfully retrieved the stored information and provided the correct response.

### 3.4 Calculator Tool

Created a Calculator Tool to perform mathematical calculations.

The calculator tool uses Python mathematical operations to process expressions.

**Test Example:**

User:
```text
Calculate 25 * 4
```

Tool Output:
```text
Calculation result: 100
```

Agent:
```text
100
```

The calculator tool successfully performed the calculation.

### 3.5 Ollama LLM Integration

Integrated the locally running `llama3.2:3b` language model using LangChain Ollama.

The language model processes user requests and selects the appropriate tool when required.

### 3.6 Agent Execution Loop

Implemented an agent execution loop to manage user interactions and tool execution.

The execution process includes:

1. Receive user input.
2. Process the request using the LLM.
3. Identify the appropriate tool.
4. Execute the selected tool.
5. Retrieve the tool result.
6. Generate a response for the user.
7. Maintain short-term conversation history.

---

## 4. Results and Evidence

The implemented AI agent was tested using different user requests.

### Test 01 – Database Creation

**Expected Result:** SQLite database is created successfully.

![Database Creation](screenshots/B01_Database_Creation.png)

### Test 02 – Memory Search

**Expected Result:** The AI agent retrieves the previously stored user name.

![Memory Search Test](screenshots/B02_Memory_Search_Test.png)

### Test 03 – Calculator Tool

**Expected Result:** The calculator tool correctly calculates 25 × 4 and returns 100.

![Calculator Tool Test](screenshots/B03_Calculator_Tool_Test.png)

### Test Summary

| Test | Result | Status |
|---|---|---|
| SQLite Database Creation | Database created successfully | Passed |
| Memory Storage | User information saved | Passed |
| Memory Search | User name retrieved successfully | Passed |
| Calculator Tool | 25 × 4 = 100 | Passed |
| Ollama Integration | LLM processed user requests | Passed |
| Agent Execution Loop | Tools executed successfully | Passed |

---

## 5. Observations

- SQLite provides a simple method for storing user information permanently.
- The Memory Search Tool can retrieve previously stored information.
- The Calculator Tool successfully performs mathematical calculations.
- The Ollama language model can select appropriate tools based on user requests.
- Combining LLMs with external tools improves the functionality of AI agents.
- Short-term conversation history helps maintain conversational context.

---

## 6. Learning Outcomes

Through this practical activity, I gained practical knowledge of:

1. Creating and managing SQLite databases using Python.
2. Storing and retrieving user information.
3. Developing custom tools using LangChain.
4. Integrating local language models using Ollama.
5. Registering multiple tools with an AI agent.
6. Implementing an agent execution loop.
7. Understanding the importance of short-term and long-term memory in AI agents.

---

## 7. Technologies and Tools Used

- Python
- Ollama
- Llama 3.2 (3B)
- LangChain
- LangChain Ollama
- SQLite
- Visual Studio Code

---

## 8. Conclusion

In this practical activity, an intelligent AI agent with memory capabilities was successfully developed using Ollama, LangChain, and SQLite.

The agent can store user information, retrieve previously stored memories, and perform mathematical calculations through its registered tools.

This practical activity provided valuable experience in developing tool-using AI agents and understanding how memory can improve AI assistant capabilities.

---

**Part B – Completed**