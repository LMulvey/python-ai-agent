import os

from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        # validate that the directory is correct
        abs_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_dir = os.path.commonpath([abs_path, target_path]) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot read "{target_path}" as it is outside the permitted working directory'

        target_path_is_file = os.path.isfile(target_path)
        if not target_path_is_file:
            return f'Error: "{target_path}" is not a file'

        with open(target_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{target_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string

    except Exception as e:
        return f"Error: Something went wrong. {e}"

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Prints file contents for a specified file path relative to the working directory. Truncates at 10,000 characters.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of the file to print the contents of, relative to the working directory (default is the working directory itself)"
                }
            }
        },
        "required": ["file_path"]
    }
}