from app.tools.calculator_tool import calculate_expression
from app.tools.time_tool import get_current_time


def test_calculator_evaluates_basic_math():
    assert calculate_expression("2 + 3 * 4") == "14"


def test_calculator_rejects_unsafe_expression():
    assert "not allowed" in calculate_expression("__import__('os').system('dir')")


def test_current_time_returns_iso_like_string():
    result = get_current_time()

    assert "T" in result
    assert "+" in result or result.endswith("Z")
