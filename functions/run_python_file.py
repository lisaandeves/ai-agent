import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file at the specified file path with the given arguments, constrained to the working directory. If no arguments are given, run it without arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path containing the python script, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="The arguments to be passed into the python script. If no arguments are given, run it without arguments.",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    try:
        full_path = os.path.join(working_directory, file_path)
    except Exception as e:
        return f"Error: {str(e)}"
    
    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'

    if full_path[-3:] != ".py":
        return f'Error: "{file_path}" is not a Python file.'
    
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(full_path)

    if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if args:
        if type(args) == list:
            all_args = ["python", full_path] + args
        elif type(args) == str:
            all_args = ["python", full_path] + args.split()
    else:
        all_args = ["python", full_path]
    
    completed_process = subprocess.run(all_args, timeout=30, capture_output=True, text=True)
    stdout = completed_process.stdout
    stderr = completed_process.stderr
    exit_code = completed_process.returncode
    return_string = f"STDOUT: {stdout}\nSTDERR: {stderr}"

    if exit_code:
        return_string += "\nProcess exited with code {exit_code}"

    if not stdout:
        return_string += "\nNo output produced."

    return return_string