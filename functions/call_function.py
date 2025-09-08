import os
import sys
from google.genai import types
from .get_file_content import get_file_content, schema_get_file_content
from .run_python_file import run_python_file, schema_run_python_file
from .write_file import write_file, schema_write_file
from .get_files_info import get_files_info, schema_get_files_info
from .config import WORK_DIR



def call_function(function_call_part, verbose=False):
    functions_map = {
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
        "get_files_info": get_files_info
    }

    function_name = function_call_part.name
    function_args = dict(function_call_part.args)
    function_result = functions_map[function_name](working_directory=WORK_DIR, **function_args)
    if verbose:
        print(f"Calling function: {function_name}({function_args})")
    else:
        print(f"- Calling function: {function_name}")

    if function_name not in functions_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={
                        "error": f"Unkown function: {function_name}"
                    }
                )
            ]
        )

    return types.Content(
        role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={
                        "result": function_result
                    }
                )
            ]
        )

available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file
        ]
    )