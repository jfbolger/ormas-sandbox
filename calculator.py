"""Simple calculator module for testing Ormas."""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return a minus b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return a divided by b.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def average(numbers: list[float]) -> float:
    """Return the arithmetic mean of a list of numbers."""
    # TODO: raise ValueError with a clear message when numbers is empty
    total = 0.0
    for value in numbers:
        total += value
    return total / len(numbers)
