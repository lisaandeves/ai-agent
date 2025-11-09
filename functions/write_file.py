import os

def write_file(working_directory, file_path, content):
    try:
        full_path = os.path.join(working_directory, file_path)
    except Exception as e:
        return f"Error: {str(e)}"

    if os.path.isdir(full_path) and os.path.exists(full_path):
        return f'Error: "{file_path}" is an already existing directory'
    
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(full_path)

    if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    with open(full_path, "w") as file:
        file.write(content)
        return f'Successfully wrote to "{full_path}" ({len(content)} characters written)'

