import json
import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError("No api key is stored")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

for _ in range(20):
    # call the model, handle responses, etc.
    completion = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
        temperature=0,
    )
    message = completion.choices[0].message
    messages.append(message)

    if message.tool_calls:
        for tool_call in message.tool_calls:
            # Execute the function using the module helper
            result_message = call_function(tool_call, verbose=args.verbose)
            
            if not result_message["content"]:
                raise ValueError("Error: The tool execution returned an empty content string.")
                
            # Print the raw text content directly so the CLI tests can read it clearly
            print(result_message["content"])

    else: 
        print(message.content)
        break

    messages.append(result_message)

    if _ == 19 and not message.tool_calls:
        print("Error: The model did not produce a final response after 20 iterations.")
        exit(1)

# 2. Print token usage metadata if verbose flag is active
if args.verbose:
    try:
        print(f"\nUser prompt: {args.user_prompt}")
        print(f"Prompt tokens: {completion.usage.prompt_tokens}")
        print(f"Response tokens: {completion.usage.completion_tokens}")
    except AttributeError:
        raise RuntimeError("Error: Token usage metadata wasn't returned by the API.")