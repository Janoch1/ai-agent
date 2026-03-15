import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):

    abs_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_path, file_path))

    outside_checker = os.path.commonpath([abs_path, target_path]) == abs_path
    file_ext = file_path.split(".")[1]

    try:
        if not outside_checker:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_ext != "py":
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]
        if args:
            command.extend(args)


        sp = subprocess.run(command, capture_output= True, text= True, timeout=30)

        output_string = ''

        if sp.returncode != 0:
            output_string = f"Process exited with code {sp.returncode}"
        if sp.stderr == '' and sp.stdout == '':
            output_string = "No output produced"
        output_string = f"STDOUT: {sp.stdout}\nSTDERR: {sp.stderr}"

        return output_string

    
    except Exception as e:
        return f"Error reading {file_path}: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="From a specific given python file, it runs it",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Python file path to be open, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)