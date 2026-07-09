import os


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes text content to a specified file path inside the permitted working directory. It automatically creates any missing subdirectories.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to the file to write, relative to the working directory (e.g., 'notes.txt' or 'pkg/config.py').",
                },
                "content": {
                    "type": "string",
                    "description": "The text content to be written into the file.",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        # 1. Get the absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)

        # 2. Construct and normalize the target file path
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # 3. Verify that the target file falls inside the working directory
        # We check the common path between the working directory and the target file
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # 4. Check if it's an actual file (fixing the target_dir typo)
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file), exist_ok=True)

        with open(target_file, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        # Wrap any unexpected standard library exceptions with the "Error:" prefix
        return f"Error: {str(e)}"