calculator_tool = {
    "type": "function",
    "function": {
        "name": "calculate",
        "description": "performs arithematic calculations on two numbers",
        "parameters": {
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "description":     "Perform basic arithmetic using two numbers. "
                                        "For percentage calculations, convert the percentage "
                                        "to a decimal and use multiplication. "
                                        "For example, 17% of 2450 means 2450 multiplied by 0.17.",
                    "enum": ["add", "subtract", "multiply", "divide"]
                },
                "a": {
                    "type": "number",
                    "description": "The first number."
                },
                "b": {
                    "type": "number",
                    "description": "The second number."
                }
            },
            "required": ["operation", "a", "b"]
        }
    }
}