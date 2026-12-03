
import ast
import operator
import sqlite3
from pathlib import Path

from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.tools import tool


# ==================================================
# 1. PROJECT CONFIGURATION
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = BASE_DIR / "memory.db"

RAG_PROJECT_DIR = Path(
    r"C:\Users\NSBMIT\RAG-University-Assistant"
)

CHROMA_DIR = RAG_PROJECT_DIR / "chroma_db"

COLLECTION_NAME = "university_handbook"


# ==================================================
# 2. INITIALIZE OLLAMA LLM
# ==================================================

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# ==================================================
# 3. INITIALIZE CHROMADB
# ==================================================

embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

vector_store = Chroma(
    collection_name=COLLECTION_NAME,
    embedding_function=embeddings,
    persist_directory=str(CHROMA_DIR)
)


# ==================================================
# 4. TOOL 1 - CALCULATOR TOOL
# ==================================================

ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def safe_calculate(expression):

    tree = ast.parse(expression, mode="eval")

    def evaluate(node):

        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):

            if isinstance(node.value, (int, float)):
                return node.value

            raise ValueError("Only numbers are allowed.")

        if isinstance(node, ast.BinOp):

            operation = ALLOWED_OPERATORS.get(
                type(node.op)
            )

            if operation is None:
                raise ValueError("Unsupported operation.")

            return operation(
                evaluate(node.left),
                evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp):

            operation = ALLOWED_OPERATORS.get(
                type(node.op)
            )

            if operation is None:
                raise ValueError("Unsupported operation.")

            return operation(
                evaluate(node.operand)
            )

        raise ValueError("Invalid mathematical expression.")

    return evaluate(tree)


@tool
def calculator_tool(expression: str) -> str:
    """Calculate mathematical expressions using numbers and basic operators."""

    try:

        result = safe_calculate(expression)

        return f"Calculation result: {result}"

    except Exception as error:

        return f"Calculation error: {error}"


# ==================================================
# 5. TOOL 2 - MEMORY SEARCH TOOL
# ==================================================

@tool
def memory_search_tool(query: str) -> str:
    """Search previously saved user information in SQLite memory database."""

    try:

        connection = sqlite3.connect(
            str(DATABASE_PATH)
        )

        cursor = connection.cursor()

        cursor.execute(
            "SELECT information FROM memories ORDER BY id DESC"
        )

        records = cursor.fetchall()

        connection.close()

        if not records:
            return "No saved memories found."

        query_lower = query.lower()

        search_words = [
            word for word in query_lower.split()
            if len(word) > 2
        ]

        matching_records = []

        for record in records:

            information = record[0]

            information_lower = information.lower()

            # Name-related questions
            if (
                "name" in query_lower
                or "who am i" in query_lower
            ):

                if "my name is" in information_lower:

                    matching_records.append(
                        information
                    )

                    continue

            # General keyword matching
            if any(
                word in information_lower
                for word in search_words
            ):

                matching_records.append(
                    information
                )

        if not matching_records:
            return "No matching memories found."

        unique_records = list(
            dict.fromkeys(matching_records)
        )

        return "\n".join(
            unique_records[:5]
        )

    except Exception as error:

        return f"Memory search error: {error}"


# ==================================================
# 6. TOOL 3 - RAG SEARCH TOOL
# ==================================================

@tool
def rag_search_tool(question: str) -> str:
    """Search University Handbook documents using ChromaDB and return relevant information with sources."""

    try:

        results = vector_store.similarity_search(
            question,
            k=4
        )

        if not results:

            return (
                "No relevant information found "
                "in the university documents."
            )

        context_parts = []

        sources = []

        for document in results:

            context_parts.append(
                document.page_content
            )

            source = document.metadata.get(
                "source",
                "Unknown PDF"
            )

            page = document.metadata.get(
                "page",
                0
            ) + 1

            source_info = (
                f"{source} - Page {page}"
            )

            if source_info not in sources:

                sources.append(
                    source_info
                )

        context = "\n\n".join(
            context_parts
        )

        source_text = "\n".join(
            f"- {source}"
            for source in sources
        )

        return (
            f"Relevant university information:\n"
            f"{context}\n\n"
            f"Sources:\n{source_text}"
        )

    except Exception as error:

        return f"RAG search error: {error}"


# ==================================================
# 7. REGISTER ALL TOOLS
# ==================================================

tools = [
    calculator_tool,
    memory_search_tool,
    rag_search_tool
]

tools_by_name = {
    selected_tool.name: selected_tool
    for selected_tool in tools
}

llm_with_tools = llm.bind_tools(tools)


# ==================================================
# 8. AGENT EXECUTION LOOP
# ==================================================

def run_agent(user_input):

    messages = [

        (
            "system",
            """
            You are an intelligent University AI Agent.

            You have access to three tools.

            1. calculator_tool:
               Use for mathematical calculations.

            2. memory_search_tool:
               Use when the user asks about previously
               saved personal information.

            3. rag_search_tool:
               Use when the user asks questions about
               university handbooks or documents.

            Always select the appropriate tool when needed.

            Do not invent university information.

            Use RAG search results for university questions.

            Provide sources when available.

            If memory search returns saved information,
            use that information in your response.
            """
        ),

        ("human", user_input)

    ]

    for _ in range(5):

        response = llm_with_tools.invoke(
            messages
        )

        messages.append(response)

        if not response.tool_calls:

            return response.content

        for tool_call in response.tool_calls:

            selected_tool = tools_by_name.get(
                tool_call["name"]
            )

            if selected_tool is None:

                result = "Requested tool was not found."

            else:

                result = selected_tool.invoke(
                    tool_call["args"]
                )

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call["id"],
                    "content": str(result)
                }
            )

    return (
        "Agent stopped after reaching "
        "the maximum tool-call limit."
    )


# ==================================================
# 9. MAIN PROGRAM
# ==================================================

def main():

    print("\n" + "=" * 55)

    print(
        "       INTELLIGENT UNIVERSITY AI AGENT"
    )

    print("=" * 55)

    print("CALCULATOR TOOL")
    print("MEMORY SEARCH TOOL")
    print("RAG SEARCH TOOL")

    print("=" * 55)

    print("\nAI Agent is ready!")

    print("Type 'exit' to stop.\n")

    while True:

        try:

            user_input = input("You: ").strip()

            if user_input.lower() == "exit":

                print("\nAI Agent stopped.")

                break

            if not user_input:
                continue

            answer = run_agent(
                user_input
            )

            print("\nAgent:", answer)

            print("\n" + "-" * 55)

        except KeyboardInterrupt:

            print("\nAI Agent stopped.")

            break

        except Exception as error:

            print("\nAgent error:", error)


# ==================================================
# 10. START APPLICATION
# ==================================================

if __name__ == "__main__":

    main()
