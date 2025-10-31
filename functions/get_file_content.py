import os
from .config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        working_abs = os.path.abspath(working_directory)
        full_abs = os.path.abspath(os.path.join(working_directory, file_path))

        if not (full_abs == working_abs or full_abs.startswith(working_abs + os.sep)):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(full_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(full_abs, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if len(f.read()) > MAX_CHARS:
                file_content_string += (
                    f'[...File "{file_path}" truncated at 10000 characters]'
                )
            return file_content_string

    except Exception as e:
        return f"Error: {e}"
