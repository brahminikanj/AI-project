from openai import OpenAI
from dotenv import load_dotenv
from tools import get_employee
import json

load_dotenv()
client = OpenAI()

tools = [
    {
        "type": "function",
        "name": "get_employee",
        "description": "Retrieve employee information using EmployeeID",
        "parameters": {
            "type": "object",
            "properties": {
                "employee_id": {
                    "type": "integer",
                    "description": "Unique ID of the employee"
                }
            },
            "required": ["employee_id"],
            "additionalProperties": False
        },
        "strict": True
    }
]


conversation_history = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "bye":
        print("Thank you, come back whenever you need me!")
        break

    conversation_history.append({
        "role": "user",
        "content": user_input
    })

    response = client.responses.create(
        model="gpt-5.4-mini",
        input=conversation_history,
        tools=tools
    )

    # Store the LLM's output
    conversation_history.extend(response.output)

    # Check whether the LLM requested a tool
    for item in response.output:

        if item.type == "function_call":

            if item.name == "get_employee":

                # Extract the employee ID
                arguments = json.loads(item.arguments)

                print("Executing tool:", item.name)

                # Execute the Python function
                result = get_employee(arguments["employee_id"])

                print("Tool result:", result)

                # Return the result to the LLM
                conversation_history.append({
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": json.dumps(result)
                })

    # Generate final response after tool execution
    if any(item.type == "function_call"
           for item in response.output):

        response = client.responses.create(
            model="gpt-5.4-mini",
            input=conversation_history
        )

        conversation_history.extend(response.output)

    print("AI:", response.output_text)