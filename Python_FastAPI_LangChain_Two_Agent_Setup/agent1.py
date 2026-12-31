import re
import operator

# Define supported operations
OPERATIONS = {
    "add": operator.add,
    "plus": operator.add,
    "+": operator.add,
    "subtract": operator.sub,
    "minus": operator.sub,
    "-": operator.sub,
    "multiply": operator.mul,
    "times": operator.mul,
    "*": operator.mul,
    "divide": operator.truediv,
    "over": operator.truediv,
    "/": operator.truediv
}

def parse_input(user_input: str):
    """
    Parse the user input and extract numbers and operation.
    Returns (num1, num2, operation_function) or raises ValueError.
    """
    # Normalize input
    text = user_input.lower().strip()

    # Extract numbers
    numbers = re.findall(r"-?\d+\.?\d*", text)
    if len(numbers) < 2:
        raise ValueError("Please provide at least two numbers.")

    num1, num2 = float(numbers[0]), float(numbers[1])

    # Find operation keyword
    for word, func in OPERATIONS.items():
        if word in text:
            return num1, num2, func

    raise ValueError("Operation not recognized. Try add, subtract, multiply, or divide.")

def ai_calculator():
    """
    {"text": "11 23 plus"}    Simple AI calculator agent.
    Takes a calculation string and returns the result.
    """
    try:
        num1, num2, operation = parse_input("11 23 plus")
        result = operation(num1, num2)
        return f"Result: {result}"
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."
    except ValueError as e:
        return f"Error: {e}"
    except Exception as e:
        return f"Unexpected error: {e}"

if __name__ == "__main__":
   ai_calculator()
