import os
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        working_abs = os.path.abspath(working_directory)
        full_abs = os.path.abspath(os.path.join(working_directory, file_path))

        if not (full_abs == working_abs or full_abs.startswith(working_abs + os.sep)):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        parent_dir = os.path.dirname(full_abs)
        if parent_dir and not os.path.exists(parent_dir):
            try:
                os.makedirs(parent_dir, exist_ok=True)
            except Exception as e:
                return f"Error: creating directory: {e}"

        with open(full_abs, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except Exception as e:
        return f"Error: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file, constrained to the working directory. Create the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to write the file, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write in the file. If not provided, create a blank file.",
            ),
        },
    ),
)
