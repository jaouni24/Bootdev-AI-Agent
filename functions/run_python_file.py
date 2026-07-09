import os
import subprocess


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file inside the working directory with optional command-line arguments.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to the Python file to execute, relative to the working directory (e.g., 'main.py' or 'tests.py').",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": "An optional list of command-line arguments to pass to the script (e.g., ['3 + 5']).",
                },
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)

        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        # Prepare the command to run the Python file
        command = ["python", target_file]
        if args:
            command.extend(args)
        completed_process = subprocess.run(
            command,
            cwd=working_dir_abs,  # Set the working directory
            stdout=subprocess.PIPE,  # Capture stdout
            stderr=subprocess.PIPE,  # Capture stderr
            text=True,  # Decode output to strings automatically
            timeout=30,  # Prevent infinite execution
        )

        stdout_output = completed_process.stdout
        stderr_output = completed_process.stderr

        if completed_process.returncode != 0:
            return f"Process exited with code {completed_process.returncode}"

        if not stdout_output.strip() and not stderr_output.strip():
            return "No output produced"
        else:
            if stdout_output:
                return f"STDOUT:\n{stdout_output}"
            if stderr_output:
                return f"STDERR:\n{stderr_output}"

    except subprocess.TimeoutExpired:
        return "Error: The process execution exceeded the 30-second time limit."
    except Exception as e:
        return f"Error: executing Python file: {e}"