import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
  try:
    # validate that the directory is correct
    abs_path = os.path.abspath(working_directory)
    target_file_path = os.path.normpath(os.path.join(abs_path, file_path))
    valid_target_file = os.path.commonpath([abs_path, target_file_path]) == abs_path

    if not valid_target_file:
        return f'Error: Cannot list "{target_file_path}" as it is outside the permitted working directory'
    
    # Validate that it is not a file
    target_path_is_dir = os.path.isdir(target_file_path)
    if target_path_is_dir:
        return f'Error: Cannot write to "{target_file_path}" as it is a directory'
    
    # Make all parent directories if they don't exist
    os.makedirs(abs_path, exist_ok=True)

    with open(target_file_path, "w") as f:
      f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
  except Exception as e:
    return f"Error: Something went wrong: {e}"

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes text content to a specified file within the working directory (overwriting if the file exists)",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Text content to write to the file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}