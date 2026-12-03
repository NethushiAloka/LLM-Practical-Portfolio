
import ast
import json
import operator
import subprocess
import time

import pyautogui
import pygetwindow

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
# STEP 2: SAFE MATHEMATICAL CALCULATOR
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

        raise ValueError("Invalid mathematical expression")

    tree = ast.parse(expression, mode="eval")

    return evaluate(tree.body)


# ==========================================
# STEP 3: CREATE CALCULATOR TOOL
# ==========================================

@tool
def calculator(expression: str) -> str:
    """
    Calculate a mathematical expression and
    display the calculation in Windows Calculator.
    """

    try:

        result = safe_calculate(expression)

        # Open Windows Calculator
        subprocess.Popen("calc.exe")

        time.sleep(2)

        # Find Calculator window
        windows = pygetwindow.getWindowsWithTitle("Calculator")

        if windows:

            windows[0].activate()

            time.sleep(1)

        # Enter calculation into Calculator
        pyautogui.hotkey("ctrl", "a")

        pyautogui.write(expression, interval=0.1)

        pyautogui.press("enter")

        return f"Calculation: {expression} = {result}"

    except Exception as e:

        return f"Calculator error: {str(e)}"


# ==========================================
# STEP 4: REGISTER TOOL WITH LLM
# ==========================================

tools = {
    "calculator": calculator
}

llm_with_tools = llm.bind_tools([calculator])

print("Calculator tool registered successfully!")


# ==========================================
# STEP 5: SYSTEM INSTRUCTION
# ==========================================

system_prompt = """
You are a helpful AI calculator assistant.

Whenever the user asks for a mathematical calculation,
you MUST call the calculator tool.

The tool name is calculator.

The calculator tool requires one parameter:
expression.

Never return tool instructions as plain JSON text.

Wait for the calculator tool result before answering.

For normal conversations, respond naturally.
"""


# ==========================================
# STEP 6: EXECUTE TOOL
# ==========================================

def execute_calculator(expression):

    return calculator.invoke({
        "expression": expression
    })


# ==========================================
# STEP 7: AGENT EXECUTION LOOP
# ==========================================

def run_agent(user_input):

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input)
    ]

    while True:

        response = llm_with_tools.invoke(messages)

        messages.append(response)

        # Method 1: Native tool calls
        if response.tool_calls:

            for tool_call in response.tool_calls:

                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                tool_id = tool_call["id"]

                if tool_name == "calculator":

                    result = execute_calculator(
                        tool_args["expression"]
                    )

                else:

                    result = f"Unknown tool: {tool_name}"

                messages.append(
                    ToolMessage(
                        content=str(result),
                        tool_call_id=tool_id
                    )
                )

            continue

        # Method 2: Handle JSON returned as text
        content = response.content

        if isinstance(content, str):

            try:

                data = json.loads(content)

                if (
                    isinstance(data, dict)
                    and data.get("name") == "calculator"
                ):

                    parameters = data.get(
                        "parameters", {}
                    )

                    expression = parameters.get("expression")

                    if not expression:
                        return "Calculator expression missing."

                    result = execute_calculator(expression)

                    return result

            except (json.JSONDecodeError, TypeError):
                pass

        return content


# ==========================================
# STEP 8: RUN THE AI AGENT
# ==========================================

def main():

    print("\n====================================")
    print("       AI CALCULATOR AGENT")
    print("====================================")

    print("Model: Llama 3.2 3B")
    print("Tool: Windows Calculator")

    print("\nType 'exit' to stop the agent.")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:

            print("Agent stopped. Goodbye!")

            break

        try:

            answer = run_agent(user_input)

            print("\nAI Agent:", answer)

        except Exception as e:

            print("\nError:", str(e))


# ==========================================
# STEP 9: START APPLICATION
# ==========================================

if __name__ == "__main__":
    main()
