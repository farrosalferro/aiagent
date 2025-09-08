import os
from .config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    rel_dir = os.path.join(working_directory, file_path)

    if not os.path.abspath(rel_dir).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(rel_dir):
        return f'Error: File not found or is not a regular file: "{rel_dir}"'
    
    try:
        with open(rel_dir, "r") as f:
            content = f.read()

        if len(content) >= MAX_CHARS:
            content = content[:MAX_CHARS] + f'[...File "{file_path}" truncated at 10000 characters]'

        return content

    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the content of the specified file path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to get the content from, relative to the working directory."
            )
        }
    )
)