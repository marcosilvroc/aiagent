import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import get_files_info

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def main(*argv):
    print("Hello from toy-agent-bootdev!")
    try:
        if sys.argv[1]:
            # print(sys.argv[1])
            messages = [
                types.Content(role="user", parts=[types.Part(text=sys.argv[1])])
            ]

            response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
            )

            if len(sys.argv) > 2 and sys.argv[2] == "--verbose":
                print(f"User prompt: {sys.argv[1]}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(
                    f"Response tokens: {response.usage_metadata.candidates_token_count}"
                )
            print(response.text)

    except Exception:
        print("Error: Prompt not provided")
        exit(1)


if __name__ == "__main__":
    main()
