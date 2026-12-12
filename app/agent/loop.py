from ollama import chat
from app.tools.calculator_schema import calculator_tool
from app.tools.dispatcher import run_tool

MAX_STEPS = 5

def run_agent(question):
    messages = [
        {
            "role": "user",
            "content": question
        }
    ]

    for step in range(MAX_STEPS):
        print(f"Step {step + 1}/{MAX_STEPS}:")
        # calling the model 
        response = chat(
            model="llama3.2",
            messages=messages,
            tools=[calculator_tool], #we are not paassing teh tool directly to the model, we are passing the tool schema
            stream = False
        )
        assistant_message = response.message
        messages.append(assistant_message)

        #checking for the tool calls in the assistant message
        if not assistant_message.tool_calls:
            print("Final Answer : ", assistant_message.content)
            return assistant_message.content

        for tool_call in assistant_message.tool_calls:
            tool_name = tool_call.function.name
            arguments = tool_call.function.arguments
            print(f"Tool Requested: {tool_name} with args: {arguments}")

            #tool execution, this is where dispatcher comes into play, it will execute the tool and return the result
            tool_result = run_tool(tool_name, arguments)
            print(f"Tool Result: {tool_result}")

            # returning the tool result back to the model for further processing                
            messages.append({
                "role": "tool",
                "name": tool_name,
                "content": str(tool_result)
            })
    print("Max steps reached.")
    return None  