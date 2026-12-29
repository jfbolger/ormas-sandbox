"""Pytest tests for calculator.py."""

import pytest

from calculator import add, average, divide, multiply, subtract


def test_basic_operations() -> None:
    assert add(2, 3) == 5
    assert subtract(10, 4) == 6
    assert multiply(3, 5) == 15
    assert divide(10, 2) == 5
    assert average([2, 4, 6]) == 4


def test_divide_by_zero() -> None:
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)
