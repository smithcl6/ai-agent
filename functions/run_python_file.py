import os
import subprocess
from google.genai import types

# This function is not safe at all. Only usning for educational purposes
def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            raise Exception(f'Cannot execute "{file_path}" as it is outside the permitted working directory') 
        if not os.path.isfile(abs_file_path):
            raise Exception(f'"{file_path}" does not exist or is not a regular file') 
        if not abs_file_path.endswith(".py"):
            raise Exception(f'"{file_path}" is not a Python file') 
        command = ["python", abs_file_path]
        if args:
            command.extend(args)
        result = subprocess.run(
            command,
            cwd=abs_working_dir,
            capture_output=True,
            text=True,
            timeout=30,
        )
        output = []
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")
        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a given python file with given arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The target python file that is executed."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of arguments to be sent to the chosen python file.",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="One of the list of arguments to be sent to the python file."
                )
            )
        },
        required=["file_path"]
    )
)