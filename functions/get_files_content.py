import os


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads and retrieves the text contents of a specific file inside the permitted working directory. Large files are safely truncated.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to the file relative to the working directory (e.g., 'main.py' or 'pkg/calculator.py').",
                },
            },
            "required": ["file_path"],
        },
    },
}


# Define the function name exactly as required by the assignment
def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        # 1. Get the absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)

        # 2. Construct and normalize the target file path
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # 3. Verify that the target file falls inside the working directory
        # We check the common path between the working directory and the target file
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # 4. Check if it's an actual file (fixing the target_dir typo)
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        MAX_CHARS = 10000

        # 5. Read the file using the validated absolute target_file path
        with open(target_file, "r", encoding="utf-8") as f:
            content = f.read(MAX_CHARS)
            
            # Check if there is more content after the limit
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        
        return content

    except Exception as e:
        # Wrap any unexpected standard library exceptions with the "Error:" prefix
        return f"Error: {str(e)}"
