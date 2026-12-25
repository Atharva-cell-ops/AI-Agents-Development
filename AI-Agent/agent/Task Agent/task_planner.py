from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def decompose_task(user_request):
    prompt = f"""
    You are an AI task Planner. Break the user request into smaller tasks.
    User request:
    {user_request}
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": "You are an AI task Planner"
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    result = response.choices[0].message.content.strip()
    tasks = []
    for line in result.splitlines():
        line = line.strip()
        if line:
            tasks.append(line)

    return tasks