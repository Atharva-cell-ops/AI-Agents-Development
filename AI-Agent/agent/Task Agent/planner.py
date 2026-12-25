from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

def build_tool_description(tools):
    descriptions = ""
    for tool in tools:
        descriptions += f"""
        Tool:
        {tool.name}
        Description:
        {tool.description}
        """
    return descriptions


def planner(state, tools):
    tool_descriptions = build_tool_description(tools)

    prompt = f"""
    You are an AI planner.
    Your job is to select the next task
    and the best tool to complete it.
    Available Tools:
    {tool_descriptions}
    User Request:
    {state["user_request"]}
    Tasks:
    {state["tasks"]}
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": "You are an AI-Planner."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return response.choices[0].message.content.strip()