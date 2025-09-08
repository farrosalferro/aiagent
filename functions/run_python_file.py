import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    dir_path = os.path.join(working_directory, file_path)
    if not os.path.abspath(dir_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory.'

    if not os.path.exists(dir_path):
        return f'Error: File "{file_path}" not found.'

    if not str(dir_path).endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        completed_process = subprocess.run(['python', str(dir_path)] + args, timeout=30, capture_output=True, text=True, cwd=os.getcwd())

        stdout = completed_process.stdout
        stderr = completed_process.stderr
        return_code = completed_process.returncode

        if stdout or stderr:
            output = f"STDOUT: {stdout}, STDERR: {stderr}"
            if completed_process.returncode != 0:
                output += f", Process exited with code {return_code}"
        else:
            output = "No output produced."

        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the given python file with additional arguments. The file is constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file to run for, relative to the working directory. Required."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="List of additional arguments passed to the python file. If not provided, no additional arguments are passed."
            )
        }
    )
)