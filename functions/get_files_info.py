import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        # validate that the directory is correct
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))

        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        target_dir_is_dir = os.path.isdir(target_dir)
        if not target_dir_is_dir:
            return f'Error: "{directory}" is not a directory'

        output_str = ''
        directory_items = os.listdir(target_dir)
        for key in directory_items:
            full_path = os.path.join(target_dir, key)
            output_str = output_str + f"- {key}: file_size={os.path.getsize(full_path)} bytes, is_dir={os.path.isdir(full_path)}\n"
        return output_str

    except Exception:
        return "Error: Something went wrong"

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
                }
            }
        }
    }
}