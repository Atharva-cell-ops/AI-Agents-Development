from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def write_code(task, research, feedback = " "):
    prompt = f"""
    you are a coding agent.
    Write the python code based on the task and research.
    Task:
    {task}
    Research:
    {research}
    Reviewer Feedback:
    {feedback}
    Return:
    1. Short explanation
    2. Complete Python code """ 

    response = client.chat.completions.create(
        model= os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content