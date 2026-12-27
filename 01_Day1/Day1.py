from openai import OpenAI 
from dotenv import load_dotenv
import os

#Load Configuration from the .env file
load_dotenv()

#Create a client that communicates with ollama
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {
            "role": "user", 
            "content": "What is the Artifical Intelligence ?"
        }
    ],
    stream=True
)

for chunk in response:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)
print()
