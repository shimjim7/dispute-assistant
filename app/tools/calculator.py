
import math

def _ok(result):
    return {"ok": True, "result": result}

def _error(message):
    return {"ok": False, "error": message}

def calculate(operation, a, b):

    #this is to take care of the case where a and b are strings and can lead to silent errors, we will convert them to float
    try:
        a = float(a)
        b = float(b)

    #type error can occur if a or b is None, value error can occur if a or b is a string that cannot be converted to float, eg "abc"    
    except (TypeError, ValueError):
        return {"ok": False, "error": "Inputs must be valid numbers."}
    
    if operation == "add":
        return _ok(round(a + b, 6))  # Round to 6 decimal places to avoid floating-point noise

    elif operation == "subtract":
        return _ok(round(a - b, 6))

    elif operation == "multiply":
        return _ok(round(a * b, 6))

    elif operation == "divide":
        if b == 0:
            return _error("Error: Cannot divide by zero.")
        return _ok(round(a / b, 6))

    else:
        return _error(f"Error: Unsupported operation: {operation}")
