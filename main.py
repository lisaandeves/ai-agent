import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

def main():
    load_dotenv()

    max_iter = 20
    current_iter = 0

    is_verbose = "--verbose" in sys.argv
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=sys.argv[1])])]
    available_functions = types.Tool(function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file
        ])
    config = types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions])

    while current_iter < max_iter:
        response = agent_loop(client, config, messages, is_verbose)
        if not response.function_calls and response.text:
            break
        current_iter += 1


def agent_loop(client, config, messages, is_verbose):
    try:
        response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages, config=config)
    except IndexError:
        print("Error: prompt not provided")
        sys.exit(1)

    for candidate in response.candidates:
        messages.append(candidate.content)

    if response.function_calls:
        for call in response.function_calls:
            result = call_function(call, is_verbose)

            if not result.parts[0].function_response.response:
                raise Exception("Bad")            
            
            function_message = result.parts[0].function_response.response["result"]

            if is_verbose:                
                print(f"-> {function_message}")

            result_message = types.Content(role="user", parts=[types.Part(text=function_message)])
            messages.append(result_message)
    else:
        print(response.text)

    return response


if __name__ == "__main__":
    main()
