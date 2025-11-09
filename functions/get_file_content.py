import os

MAX_CHARS = 10000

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