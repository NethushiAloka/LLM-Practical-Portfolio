
import ast
import operator
import platform
import subprocess
import time
from pathlib import Path
from datetime import datetime

import pyautogui
import pygetwindow
import psutil

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)


# ==========================================
# STEP 1: INITIALIZE OLLAMA LLM
# ==========================================

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

print("Ollama LLM initialized successfully!")


# ==========================================
# STEP 2: SAFE CALCULATOR FUNCTION
# ==========================================

def safe_calculate(expression):

    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos
    }

    def evaluate(node):

        if isinstance(node, ast.Constant):

            if isinstance(node.value, (int, float)):
                return node.value

        elif isinstance(node, ast.BinOp):

            operation = allowed_operators.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operator")

            return operation(
                evaluate(node.left),
                evaluate(node.right)
            )

        elif isinstance(node, ast.UnaryOp):

            operation = allowed_operators.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operator")

            return operation(evaluate(node.operand))

        raise ValueError("Invalid expression")

    tree = ast.parse(expression, mode="eval")

    return evaluate(tree.body)


# ==========================================
# STEP 3: CALCULATOR TOOL
# ==========================================

@tool
def calculator(expression: str) -> str:
    """Calculate mathematical expressions and open Windows Calculator."""

    try:

        result = safe_calculate(expression)

        subprocess.Popen("calc.exe")

        time.sleep(2)

        windows = pygetwindow.getWindowsWithTitle("Calculator")

        if windows:
            windows[0].activate()
            time.sleep(0.5)

        pyautogui.write(expression, interval=0.1)
        pyautogui.press("enter")

        return f"{expression} = {result}"

    except Exception as e:

        return f"Calculator error: {str(e)}"


# ==========================================
# STEP 4: DATE AND TIME TOOL
# ==========================================

@tool
def get_current_datetime() -> str:
    """Retrieve the current local date and time."""

    current_time = datetime.now().astimezone()

    return current_time.strftime(
        "Date: %Y-%m-%d\nTime: %I:%M:%S %p\nTimezone: %Z"
    )


# ==========================================
# STEP 5: NOTEPAD TOOL
# ==========================================

@tool
def open_notepad(text: str) -> str:
    """Open Windows Notepad and write the provided text."""

    try:

        subprocess.Popen(["notepad.exe"])

        time.sleep(2)

        windows = pygetwindow.getWindowsWithTitle("Notepad")

        if windows:
            windows[0].activate()
            time.sleep(0.5)

        pyautogui.write(text, interval=0.03)

        return "Notepad opened and text written successfully."

    except Exception as e:

        return f"Notepad error: {str(e)}"


# ==========================================
# STEP 6: FILE SEARCH TOOL
# ==========================================

@tool
def search_files(directory: str, pattern: str) -> str:
    """
    Search for files by name or extension
    inside a specified directory and its subfolders.

    Example pattern: *.pdf
    """

    try:

        folder = Path(directory)

        if not folder.exists() or not folder.is_dir():
            return "Directory does not exist."

        results = list(folder.rglob(pattern))

        if not results:
            return "No matching files found."

        output = [
            str(file) for file in results[:100]
            if file.is_file()
        ]

        return (
            f"Found {len(results)} matching items "
            f"(showing up to 100):\n"
            + "\n".join(output)
        )

    except Exception as e:

        return f"File search error: {str(e)}"


# ==========================================
# STEP 7: FILE CREATION TOOL
# ==========================================

@tool
def create_text_file(
    file_path: str,
    content: str
) -> str:
    """Create a text file with the provided content."""

    try:

        path = Path(file_path)

        if path.exists():
            return "File already exists. No changes were made."

        if path.suffix.lower() != ".txt":
            return "Only .txt files are supported."

        path.parent.mkdir(parents=True, exist_ok=True)

        path.write_text(
            content,
            encoding="utf-8"
        )

        return f"File created successfully: {path.resolve()}"

    except Exception as e:

        return f"File creation error: {str(e)}"


# ==========================================
# STEP 8: SYSTEM INFORMATION TOOL
# ==========================================

@tool
def get_system_information() -> str:
    """Retrieve operating system, processor and memory information."""

    try:

        system = platform.system()

        version = platform.version()

        processor = platform.processor()

        architecture = platform.architecture()[0]

        total_memory = psutil.virtual_memory().total / (
            1024 ** 3
        )

        available_memory = psutil.virtual_memory().available / (
            1024 ** 3
        )

        cpu_cores = psutil.cpu_count(logical=False)

        logical_cores = psutil.cpu_count(logical=True)

        information = f"""
SYSTEM INFORMATION

Operating System: {system}
OS Version: {version}
Processor: {processor}
Architecture: {architecture}

Physical CPU Cores: {cpu_cores}
Logical CPU Cores: {logical_cores}

Total RAM: {total_memory:.2f} GB
Available RAM: {available_memory:.2f} GB
"""

        return information

    except Exception as e:

        return f"System information error: {str(e)}"


# ==========================================
# STEP 9: REGISTER ALL TOOLS WITH LLM
# ==========================================

tools = {
    "calculator": calculator,
    "get_current_datetime": get_current_datetime,
    "open_notepad": open_notepad,
    "search_files": search_files,
    "create_text_file": create_text_file,
    "get_system_information": get_system_information
}

llm_with_tools = llm.bind_tools(list(tools.values()))

print("All 6 tools registered successfully!")


# ==========================================
# STEP 10: SYSTEM INSTRUCTIONS
# ==========================================

system_prompt = """
You are a helpful Windows AI Assistant.

You have access to the following tools:

1. Calculator:
   Use for all mathematical calculations.

2. Date and Time:
   Use to retrieve the current date and time.

3. Notepad:
   Use to open Windows Notepad and write user-provided text.

4. File Search:
   Use to search for files by name or extension
   in a specified directory.

5. File Creation:
   Use to create text files with user-provided content.

6. System Information:
   Use to retrieve operating system, processor,
   CPU cores and RAM information.

IMPORTANT RULES:

- Always use the appropriate tool when required.
- Never invent calculation results.
- Never invent system information.
- Use the exact directory provided by the user.
- Do not overwrite existing files.
- If required information is missing, ask the user.
- Explain tool results clearly.
"""


# ==========================================
# STEP 11: AGENT EXECUTION LOOP
# ==========================================

def run_agent(user_input):

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input)
    ]

    max_iterations = 5

    for _ in range(max_iterations):

        response = llm_with_tools.invoke(messages)

        messages.append(response)

        if not response.tool_calls:

            return response.content

        for tool_call in response.tool_calls:

            tool_name = tool_call["name"]

            tool_args = tool_call["args"]

            tool_id = tool_call["id"]

            print(f"\nExecuting tool: {tool_name}")

            if tool_name in tools:

                try:

                    result = tools[tool_name].invoke(tool_args)

                except Exception as e:

                    result = f"Tool execution error: {str(e)}"

            else:

                result = f"Unknown tool: {tool_name}"

            print(f"Tool result: {result}")

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_id
                )
            )

    return "Maximum agent iterations reached."


# ==========================================
# STEP 12: MAIN APPLICATION
# ==========================================

def main():

    print("\n========================================")
    print("       MULTI-TOOL AI AGENT")
    print("========================================")

    print("Model: Llama 3.2 3B")

    print("\nAvailable Tools:")

    for number, name in enumerate(tools, start=1):
        print(f"{number}. {name}")

    print("\nType 'exit' to stop the agent.")

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit"]:

            print("\nAgent stopped. Goodbye!")

            break

        if not user_input:
            continue

        try:

            answer = run_agent(user_input)

            print("\nAI Agent:", answer)

        except Exception as e:

            print("\nError:", str(e))


# ==========================================
# STEP 13: START APPLICATION
# ==========================================

if __name__ == "__main__":
    main()
