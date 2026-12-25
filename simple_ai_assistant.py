from openai import OpenAI
from dotenv import load_dotenv 
import os

load_dotenv() # looks for .env file by default 

base_url = os.getenv("BASE_URL") 
api_key = os.getenv("API_KEY")
model = os.getenv("MODEL")

if not model:
    raise ValueError("MODEL environment variable is not set")

client = OpenAI(
    base_url=base_url, # ollama serve
    api_key=api_key # ollama needs no api key 
) 

messages = []

messages.append(
    {
        "role": "system", 
        "content": "Act as a Funny Person & Respond within 20 words always"
    },
)

while True:
    user_input = input("\nYou: ") 
    if user_input.lower() in ["exit", "quit", "bye", "goodbye"]: 
        break 

    messages.append(
        {
            "role": "user", 
            "content": user_input
        }
    )

    response = client.chat.completions.create(
        model=model, 
        messages=messages
    )

    messages.append(
        {
            "role": "assistant", 
            "content": response.choices[0].message.content
        }
    )

    print("Assistant: ", response.choices[0].message.content) # response from the LLM Model: qwen3:4b
    print(response.choices[0].message.role)
# ollma -> JSON -> Python Object called ChatCompletion (OpenAPI standards) 