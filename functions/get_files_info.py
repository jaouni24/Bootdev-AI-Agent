import os


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        # Get the absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # Construct and normalize the target directory path
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # Verify that the target directory falls inside the working directory
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        # Check if it's an actual directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
            
        # Determine the correct header based on the directory parameter
        if directory == ".":
            header = "Result for current directory:\n"
        else:
            header = f"Result for '{directory}' directory:\n"
            
        # List items in the directory and sort them for consistency
        items = sorted(os.listdir(target_dir))
        lines = []
        
        for item in items:
            # Construct the absolute path for each item to query its properties
            item_path = os.path.join(target_dir, item)
            
            is_dir = os.path.isdir(item_path)
            file_size = os.path.getsize(item_path)
            
            # Format according to the requested string structure
            lines.append(f"  - {item}: file_size={file_size} bytes, is_dir={is_dir}")
            
        return header + "\n".join(lines)
        
    except Exception as e:
        return f"Error: {str(e)}"
