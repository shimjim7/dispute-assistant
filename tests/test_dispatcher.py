
from app.tools.dispatcher import run_tool


def test_valid_tool():
    result = run_tool(
        "calculate",
        {"operation": "add", "a": 10, "b": 5}
    )

    assert result == {"ok": True, "result": 15}


def test_unknown_tool():
    result = run_tool("unknown_tool", {})

    assert result["ok"] is False
    assert "unknown_tool" in result["error"]


def test_invalid_arguments():
    result = run_tool("calculate", {"a": 10})

    assert result["ok"] is False
    assert "error" in result
