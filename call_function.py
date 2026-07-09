import json
from collections.abc import Callable
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_files_content import get_file_content, schema_get_file_content
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import schema_write_file, write_file

available_functions = [
    schema_get_files_info,
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file
]

def call_function(tool_call, verbose: bool = False) -> dict:
    function_name = tool_call.function.name
    function_args = json.loads(tool_call.function.arguments or "{}")
    
    # Securely set the working directory context. 
    # This overwrites any hallucinated 'working_directory' arguments sent by the LLM.
    function_args["working_directory"] = "./calculator"

    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else: 
        print(f" - Calling function: {function_name}")

    function_map: dict[str, Callable[..., str]] = {
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
        "get_files_info": get_files_info
    }

    if function_name in function_map:
        try:
            result = function_map[function_name](**function_args)
            return {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": function_name,  # <--- FIXED: Added this key so main.py doesn't throw a KeyError!
                "content": result,
            }
        except Exception as e:
            return {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": function_name,  # <--- FIXED: Added here too for error states
                "content": f"Error: {str(e)}",
            }
            
    # Fallback if the function name isn't in the map
    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "name": function_name,
        "content": f"Error: Function '{function_name}' is not recognized.",
    }