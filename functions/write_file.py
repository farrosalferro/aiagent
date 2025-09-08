import os
from google.genai import types


def write_file(working_directory, file_path, content):
    rel_dir = os.path.join(working_directory, file_path)
    if not os.path.abspath(rel_dir).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        if not os.path.exists(os.path.dirname(rel_dir)):
            os.makedirs(os.path.dirname(rel_dir), exist_ok=True)

        with open(rel_dir, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwritten the content of the specified file path with the given content, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to write in, relative to the working directory. If the file does not exist, create one."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to be written inside the file."
            )
        }
    )
)