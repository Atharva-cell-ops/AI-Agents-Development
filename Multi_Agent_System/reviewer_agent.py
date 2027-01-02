from openai import OpenAI
from dotenv import load_dotenv
import json
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def review(task, code):
    prompt = f"""
    You are an Reviewing Agent.
    Task:
    {task}
    Solution:
    {code}
    Check:
    1. Correctness
    2. Common Syntax
    3. Logic
    4. Missing values
    5. Possible improvements

    Reply with ONLY valid JSON in this format:
    {{
        "status": "approved",
        "feedback": "The solution is correct"
    }}
    Use "needs_revision" for status if there are any issues.
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    content = response.choices[0].message.content.strip()
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {
            "status": "needs_revision",
            "feedback": content,
        }