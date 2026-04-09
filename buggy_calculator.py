# buggy_calculator.py
# A simple calculator with intentional style issues for lab use

def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b

def subtract(a: float, b: float) -> float:
    """Return the difference of a and b."""
    return a - b

def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b

def divide(a: float, b: float) -> float:
    """Return the quotient of a divided by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def calculate(op: str, x: float, y: float) -> float:
    """Perform a calculation on x and y using the given operator."""
    if op == "add":
        return add(x, y)
    elif op == "subtract":
        return subtract(x, y)
    elif op == "multiply":
        return multiply(x, y)
    elif op == "divide":
        return divide(x, y)
    else:
        raise ValueError(f"Unsupported operation: {op}")

def main() -> None:
    """Demonstrate all calculator operations with sample inputs."""
    print(f"Add (10 + 5): {calculate('add', 10, 5)}")
    print(f"Subtract (10 - 5): {calculate('subtract', 10, 5)}")
    print(f"Multiply (10 * 5): {calculate('multiply', 10, 5)}")
    try:
        print(f"Divide (10 / 5): {calculate('divide', 10, 5)}")
        print(f"Divide (10 / 0): {calculate('divide', 10, 0)}")
    except ValueError as error:
        print(f"Division error: {error}")


if __name__ == "__main__":
    main()
