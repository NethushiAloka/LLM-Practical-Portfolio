
import sqlite3
import ast
import operator
import re
from pathlib import Path
from datetime import datetime

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage,
    ToolMessage
)


# ==========================================
# 1. DATABASE CONFIGURATION
# ==========================================

DB_PATH = Path(__file__).with_name("memory.db")


def create_database():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            information TEXT NOT NULL,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()

    print("Memory Database Ready!")


# ==========================================
# 2. SAVE USER INFORMATION
# ==========================================

def save_memory(information):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM memories WHERE information = ?",
        (information,)
    )

    if cursor.fetchone():
        conn.close()
        return

    created_at = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    cursor.execute(
        """
        INSERT INTO memories (information, created_at)
        VALUES (?, ?)
        """,
        (information, created_at)
    )

    conn.commit()
    conn.close()

    print("[MEMORY] Information saved successfully!")


# ==========================================
# 3. AUTOMATIC MEMORY DETECTION
# ==========================================

def detect_user_memory(user_input):

    patterns = [
        r"\bmy name is ([a-zA-Z][a-zA-Z ]{0,40})[.!?]*$",
        r"\bi am a ([a-zA-Z][a-zA-Z ]{0,40})[.!?]*$",
        r"\bi study ([a-zA-Z][a-zA-Z ]{0,40})[.!?]*$",
        r"\bi like ([a-zA-Z][a-zA-Z ]{0,40})[.!?]*$"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            user_input.strip(),
            re.IGNORECASE
        )

        if match:
            save_memory(user_input.strip())
            return


# ==========================================
# 4. SAFE CALCULATOR
# ==========================================

def calculate_expression(expression):

    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    unary_operators = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg
    }

    def evaluate(node):

        if isinstance(node, ast.Constant):

            if type(node.value) in (int, float):
                return node.value

            raise ValueError("Invalid number")

        elif isinstance(node, ast.BinOp):

            op_type = type(node.op)

            if op_type not in allowed_operators:
                raise ValueError("Operator not allowed")

            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError("Exponent too large")

            result = allowed_operators[op_type](left, right)

            if isinstance(result, (int, float)) and abs(result) > 1e100:
                raise ValueError("Result too large")

            return result

        elif isinstance(node, ast.UnaryOp):

            op_type = type(node.op)

            if op_type not in unary_operators:
                raise ValueError("Unary operator not allowed")

            return unary_operators[op_type](
                evaluate(node.operand)
            )

        raise ValueError("Invalid mathematical expression")

    tree = ast.parse(expression, mode="eval")

    return evaluate(tree.body)


# ==========================================
# 5. CALCULATOR TOOL
# ==========================================

@tool
def calculator_tool(expression: str) -> str:
    """Perform mathematical calculations."""

    try:

        result = calculate_expression(expression)

        return f"Calculation result: {result}"

    except Exception as error:

        return f"Calculation error: {error}"


# ==========================================
# 6. MEMORY SEARCH TOOL
# ==========================================

@tool
def memory_search_tool(query: str) -> str:
    """Search previously stored user information in SQLite memory."""

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    normalized_query = query.lower()

    # Special handling for name-related questions
    if "name" in normalized_query:

        cursor.execute("""
            SELECT information, created_at
            FROM memories
            WHERE LOWER(information) LIKE '%my name is%'
            ORDER BY id DESC
            LIMIT 10
        """)

    else:

        keywords = re.findall(
            r"[a-zA-Z0-9]+",
            normalized_query
        )

        stop_words = {
            "what", "is", "my", "the", "a",
            "an", "do", "you", "about", "me",
            "remember", "tell", "please", "i"
        }

        keywords = [
            word for word in keywords
            if word not in stop_words
        ]

        if not keywords:

            cursor.execute("""
                SELECT information, created_at
                FROM memories
                ORDER BY id DESC
                LIMIT 10
            """)

        else:

            conditions = " OR ".join(
                ["LOWER(information) LIKE ?" for _ in keywords]
            )

            parameters = [
                f"%{word}%"
                for word in keywords
            ]

            cursor.execute(
                f"""
                SELECT information, created_at
                FROM memories
                WHERE {conditions}
                ORDER BY id DESC
                LIMIT 10
                """,
                parameters
            )

    results = cursor.fetchall()
    conn.close()

    if not results:
        return "No matching memories found."

    output = []

    for information, created_at in results:

        output.append(
            f"Information: {information} | Saved: {created_at}"
        )

    return "\n".join(output)


# ==========================================
# 7. INITIALIZE OLLAMA LLM
# ==========================================

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# ==========================================
# 8. REGISTER TOOLS
# ==========================================

tools = [
    calculator_tool,
    memory_search_tool
]

tools_by_name = {
    selected_tool.name: selected_tool
    for selected_tool in tools
}

llm_with_tools = llm.bind_tools(tools)


# ==========================================
# 9. SYSTEM INSTRUCTION
# ==========================================

system_message = SystemMessage(
    content="""
You are an intelligent student AI assistant.

You have two tools:

1. calculator_tool:
Use this for mathematical calculations.

2. memory_search_tool:
Use this whenever the user asks about
previously shared personal information.

Examples:
- What is my name?
- What do you remember about me?
- What do I study?
- What do I like?

Always search memory before answering
questions about stored personal information.

Use the search results to answer accurately.

Never invent personal information.

You can communicate in English or Sinhala.
"""
)


# ==========================================
# 10. AGENT EXECUTION LOOP
# ==========================================

conversation_history = []


def run_agent(user_input):

    detect_user_memory(user_input)

    messages = (
        [system_message]
        + conversation_history
        + [HumanMessage(content=user_input)]
    )

    for iteration in range(5):

        response = llm_with_tools.invoke(messages)

        messages.append(response)

        if not response.tool_calls:

            answer = response.content

            conversation_history.append(
                HumanMessage(content=user_input)
            )

            conversation_history.append(
                AIMessage(content=answer)
            )

            if len(conversation_history) > 20:
                del conversation_history[:-20]

            return answer

        for tool_call in response.tool_calls:

            tool_name = tool_call["name"]
            tool_args = tool_call["args"]

            print(f"\n[TOOL SELECTED] {tool_name}")
            print(f"[TOOL ARGUMENTS] {tool_args}")

            selected_tool = tools_by_name.get(tool_name)

            if selected_tool:

                try:
                    tool_result = selected_tool.invoke(tool_args)

                except Exception as error:
                    tool_result = f"Tool error: {error}"

            else:
                tool_result = "Unknown tool."

            print(f"[TOOL RESULT] {tool_result}")

            messages.append(
                ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_call["id"]
                )
            )

    return "Maximum tool execution limit reached."


# ==========================================
# 11. MAIN PROGRAM
# ==========================================

def main():

    create_database()

    print("\n===================================")
    print("   INTELLIGENT STUDENT AI AGENT")
    print("===================================")
    print("SHORT-TERM MEMORY")
    print("LONG-TERM SQLITE MEMORY")
    print("WORKING MEMORY")
    print("===================================")

    print("\nYou can start chatting with your AI Agent.")
    print("Type 'exit' to stop.")

    while True:

        try:

            user_input = input("\nYou: ").strip()

            if user_input.lower() == "exit":

                print("\nAI Agent stopped.")
                break

            if not user_input:
                continue

            answer = run_agent(user_input)

            print("\nAgent:", answer)

            print("\n[SHORT-TERM MEMORY] Conversation updated.")

        except KeyboardInterrupt:

            print("\nAI Agent stopped.")
            break

        except Exception as error:

            print("\n[ERROR]", error)


# ==========================================
# 12. START APPLICATION
# ==========================================

if __name__ == "__main__":
    main()
