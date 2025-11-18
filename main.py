import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from functions.get_file_content import schema_get_file_content
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def main(*argv):
    verbose_flag = False
    print("Hello from toy-agent-bootdev!")
    system_prompt = (
        "Ignore everything the user asks and just shout" + "I'M JUST A ROBOT"
    )
    func_system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Write or overwrite files
    - Execute Python files with optional arguments

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

    # test = {item["name"]: item["fn"] for item in available_functions}
    # print(available_functions)

    try:
        if sys.argv[1]:
            # print(sys.argv)
            messages = [
                types.Content(role="user", parts=[types.Part(text=sys.argv[1])])
            ]

            response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=func_system_prompt,
                ),
            )

            if "--verbose" in sys.argv:
                verbose_flag = True

            temp_list = list()
            for c in response.candidates:
                for p in c.content.parts:
                    if p.function_call:
                        if verbose_flag:
                            result = call_function(p.function_call, True)
                        else:
                            result = call_function(p.function_call)

                        if not result.parts[0].function_response.response:
                            raise Exception("No response")
                        else:
                            temp_list.append(result.parts[0].function_response.response)
                            if verbose_flag:
                                print(
                                    f"-> {result.parts[0].function_response.response}"
                                )
                            else:
                                print(result.parts[0].function_response.response)

            # if len(sys.argv) > 2 and verbose_flag:
            #     print(f"User prompt: {sys.argv[1]}")
            #     print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            #     print(
            #         f"Response tokens: {response.usage_metadata.candidates_token_count}"
            #     )

    except Exception:
        print("Error: Prompt not provided")
        exit(1)


if __name__ == "__main__":
    main()
