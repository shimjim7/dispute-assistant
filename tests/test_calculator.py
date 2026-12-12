from app.tools.calculator import calculate


def test_add():
    assert calculate("add", 10, 5) == 15

def test_subtract():
    assert calculate("subtract", 10, 5) == 5

def test_multiply():
    assert calculate("multiply", 10, 5) == 50

def test_divide():
    assert calculate("divide", 10, 5) == 2

def test_divide_by_zero():
    assert calculate("divide", 10, 0) == "Error: Cannot divide by zero."

def test_power():
    assert calculate("power", 2, 3) == 8

def test_unsupported_operation():
    assert calculate("modulo", 10, 5) == "Error: Unsupported operation: modulo"