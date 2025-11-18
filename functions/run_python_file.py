import os, subprocess, sys
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        working_abs = os.path.abspath(working_directory)
        full_abs = os.path.abspath(os.path.join(working_directory, file_path))

        if not (full_abs == working_abs or full_abs.startswith(working_abs + os.sep)):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(full_abs):
            return f'Error: File "{file_path}" not found.'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        try:
            if args:
                cmd = [sys.executable, file_path, *args]
            else:
                cmd = [sys.executable, file_path]

            result = subprocess.run(
                cmd, cwd=working_directory, capture_output=True, timeout=30, text=True
            )

            if not result.stderr and not result.stdout:
                return "No output produced."
            if result.returncode != 0:
                return f'STDOUT:\n{result.stdout}\nSTDEER:\n{result.stderr}\n"Process exited with code {result.returncode}"'
            return f"STDOUT:\n{result.stdout}\nSTDEER:\n{result.stderr}\n"

        except Exception as e:
            return f"Error: executing Python file: {e}"

    except Exception as e:
        return f"Error: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a python file and returns the output from the interpreter, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path where to find and run the python file, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
    ),
)
