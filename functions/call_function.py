import os
from google.genai import types
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file

def call_function(function_call, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    kwargs = function_call.args
    kwargs["working_directory"] = "./calculator"

    result = ""

    match function_call.name:
        case "get_file_content":
            result = get_file_content(**kwargs)
        case "get_files_info":
            result = get_files_info(**kwargs)
        case "run_python_file":
            result = run_python_file(**kwargs)
        case "write_file":
            result = write_file(**kwargs)
        case _:
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=function_call.name,
                        response={"error": f"Unknown function: {function_call.name}"},
                    )
                ],
            )
        
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call.name,
                response={"result": result},
            )
        ],
    )