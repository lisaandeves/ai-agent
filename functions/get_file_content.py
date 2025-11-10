import os
from google.genai import types

MAX_CHARS = 10000

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of a file and returns it as a string, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to read the file from, relative to the working directory.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):    
    try:
        full_path = os.path.join(working_directory, file_path)
    except Exception as e:
        return f"Error: {str(e)}"

    if not os.path.isfile(full_path):
        return f'Error: "{file_path}" is not a file path'
    
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(full_path)

    if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    with open(full_path, "r") as file:
        file_content_string = file.read(MAX_CHARS)
        return file_content_string