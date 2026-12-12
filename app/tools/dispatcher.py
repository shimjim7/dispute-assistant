from app.tools.calculator import calculate

AVAILABLE_TOOLS = {
    "calculate": calculate
}

def run_tool(name, args):
    function = AVAILABLE_TOOLS.get(name)
    if function is None:
        return f"Error: Unknown tool '{name}'"

    try:
        return function(**args)
    except (TypeError, ValueError, OverflowError) as exc:
        return f"Error: {exc}"

    