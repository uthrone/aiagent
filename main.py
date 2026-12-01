import os,argparse,json,sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError("OPENROUTER_API_KEY is not set")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)





def main():
    
    parser = argparse.ArgumentParser()
    parser.add_argument("user_prompt", type=str)
    
   
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    

    messages = [{"role": "system", "content": system_prompt},{"role": "user", "content": args.user_prompt},]
    if args.verbose:
            print(f"User prompt: {args.user_prompt}")
    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions
        )
        messages.append(response.choices[0].message)

        if response.usage is None:
            raise RuntimeError("Usage is None")
        if args.verbose:
            
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
            
        
    

        
        message = response.choices[0].message
        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                if not result_message["content"]:
                    raise Exception(f"Empty result from function {tool_call.function.name}")
                messages.append(result_message)
                if args.verbose:
                    print(f"-> {result_message['content']}")

        else:
            print(message.content)
            return
    print("agent reached its iteration limit without producing a final response")
    sys.exit(1)




if __name__ == "__main__":
    main()
