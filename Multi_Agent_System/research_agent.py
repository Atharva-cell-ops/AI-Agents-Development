from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def research(task):
    prompt = f"""
    You are a Research Agent.
    your job is to reseach the following task.
    task:
    {task}
    Provide:
    Important concepts
    key facts
    relevant examples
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
    return response.choices[0].message.content