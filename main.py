import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info

from prompts import system_prompt


def main():
    if len(sys.argv) == 1:
        print("Error: No prompt provided.")
        sys.exit(1)

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    is_verbose = "--verbose" in sys.argv
    filtered_prompt = " ".join(list(filter(lambda x: x != "--verbose", sys.argv[1:])))

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
        ]
    )


    response = client.models.generate_content(
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
        model="gemini-2.0-flash-001",
        contents=[filtered_prompt],
    )

    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.candidates_token_count

    if is_verbose:
        print(f"User prompt: {filtered_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")
    else:
        if not response.function_calls:
            print(response.text)
        else:
            for function_call_part in response.function_calls:
                print(f"Calling function: {function_call_part.name}({function_call_part.args})")

if __name__ == "__main__":
    main()