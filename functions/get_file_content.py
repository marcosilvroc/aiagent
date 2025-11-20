import os

from google.genai import types

from config import MAX_CHARS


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


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads a file content and returns it, the amount of content is limited to the first {MAX_CHARS} characters, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path containing the directory to read the contents from, relative to the working directory.",
            ),
        },
    ),
)
