import os
import sys
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from function_importer import available_functions, call_function

def create_arg_parser():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    return parser

def contact_llm(client, messages, args):
    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt, 
            tools=[available_functions],
        )
    )
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if response.usage_metadata == None:
        raise RuntimeError("usage_metadata is None")
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    function_responses = []
    if response.function_calls:
        for function_call in response.function_calls:
            
            result = call_function(function_call, args.verbose)

            if len(result.parts) == 0:
                raise Exception("Error: Function call result has no parts")
            elif result.parts[0].function_response == None:
                raise Exception("Error: Function call result parts are None")
            elif result.parts[0].function_response.response == None:
                raise Exception("Error: Function call result parts response is None")
            
            if args.verbose:
                print(f"-> {result.parts[0].function_response.response}")
            function_responses.append(result.parts[0])

        messages.append(types.Content(role="user", parts=function_responses))
    else:
        print(response.text)
        return True
    return False
        


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API KEY is None")
    
    client = genai.Client(api_key=api_key)
    args = create_arg_parser().parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(5):
        llm_finished = contact_llm(client, messages, args)
        if llm_finished:
            return 0
    sys.exit("LLM did not finish.")

    


if __name__ == "__main__":
    main()
