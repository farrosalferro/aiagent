import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    dir_path = os.path.join(working_directory, directory)
    if not os.path.abspath(dir_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(dir_path):
        return f'Error: "{directory}" is not a directory'

    try:
        output = []
        for file_name in os.listdir(dir_path):
            rel_path = os.path.join(dir_path, file_name)
            output.append(f"- {file_name}: file_size={os.path.getsize(rel_path)} bytes, is_dir={os.path.isdir(rel_path)}")

        return "\n".join(output)

    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself."
            )
        }
    )
)