# agent2.py
"""
A simple AI-like agent that:
1. Takes a number as input.
2. Produces its multiplication table (1 to 10).
"""

def ai_table_agent(text: str):
    """
    Takes a number and returns its multiplication table.
    """
    try:
        number = int(text)
        table = []
        for i in range(1, 11):
            table.append(f"{number} x {i} = {number * i}")
        return "\n".join(table)
    except ValueError:
        return "Error: Please provide a valid integer"