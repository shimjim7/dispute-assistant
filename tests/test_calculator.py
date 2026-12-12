from app.tools.calculator import calculate


def test_basic_operations():
    assert calculate("add", 2, 3) == {"ok": True, "result": 5}
    assert calculate("subtract", 5, 3) == {"ok": True, "result": 2}
    assert calculate("multiply", 4, 3) == {"ok": True, "result": 12}
    assert calculate("divide", 6, 3) == {"ok": True, "result": 2}


def test_float_noise_is_rounded():
    assert calculate("multiply", 2450, 0.17) == {"ok": True, "result": 416.5}


def test_numeric_strings_are_converted_not_concatenated():
    assert calculate("add", "2", "3") == {"ok": True, "result": 5}


def test_non_numeric_input_returns_error():
    result = calculate("add", "abc", 3)
    assert result["ok"] is False
    assert "error" in result


def test_missing_input_returns_error():
    assert calculate("add", None, 3)["ok"] is False


def test_divide_by_zero_returns_error():
    result = calculate("divide", 5, 0)
    assert result["ok"] is False
    assert "zero" in result["error"].lower()


def test_unknown_operation_returns_error():
    assert calculate("power", 2, 3)["ok"] is False