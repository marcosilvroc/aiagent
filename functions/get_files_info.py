import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        full_abs = os.path.abspath(os.path.join(working_directory, directory))
        working_abs = os.path.abspath(working_directory)

        if full_abs == working_abs:
            output_msg = "Result for current directory:"
        else:
            output_msg = f"Result for '{directory}' directory:"

        if not (full_abs == working_abs or full_abs.startswith(working_abs + os.sep)):
            return f'{output_msg}\n    Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(full_abs):
            return f'{output_msg}\n    Error: "{directory}" is not a directory'

        for item in os.listdir(full_abs):
            path = os.path.join(full_abs, item)
            item_msg = f"- {item}: file_size={os.path.getsize(path)} bytes, is_dir={os.path.isdir(path)}"
            output_msg += "\n" + item_msg

        return output_msg

    except Exception as e:
        return f"Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
