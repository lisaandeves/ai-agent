import os

def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
    except Exception as e:
        return f"Error: {str(e)}"

    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    
    abs_working_directory = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(full_path)

    if not abs_directory.startswith(abs_working_directory):
        return f'Result for \'{directory}\' directory:\n    Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    return f"Result for '{directory}' directory:\n{get_directory_contents(full_path)}"

def get_directory_contents(directory):
    contents_string = ""

    contents = os.listdir(directory)
    for item in contents:
        file_path = os.path.join(directory, item)
        file_size = os.path.getsize(file_path)
        is_dir = os.path.isdir(file_path)
        contents_string += f" - {item}: file-size={file_size} bytes, is_dir={is_dir}\n"
    
    return contents_string
