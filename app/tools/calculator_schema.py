from app.tools import calculator


calculator_tool = {
    "type": "function",
    "function": {
        "name": "calculate",
        "description": "Perform basic arithmetic using numbers. "
                        "For percentage calculations, convert the percentage to a decimal and use multiplication. "
                        "For example, 17% of 2450 means 2450 multiplied by 0.17.",
        "parameters": {
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "enum": ["add", "subtract", "multiply", "divide"]
                },
                "a": {"type": "number"},
                "b": {"type": "number"}
            },
            "required": ["operation", "a", "b"],
            "additionalProperties": False
        }
    }
}