from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key= os.getenv("API_KEY")
)

def build_tool_descriptions(tools):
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
    tool_descriptions = build_tool_descriptions(tools)
    tool_names = [tool.name for tool in tools]
    prompt = f"""
    You are a planner. Your job is to decide ONLY the next action.
    Available Tools:
    {tool_descriptions}
    Or reply FINISH if you have enough information to answer.
    User Request:
    {state["user_request"]}
    Completed Actions:
    {state["actions"]}
    Previous Observations:
    {state["observations"]}
    Reply with ONLY one tool name or FINISH.
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": "Respond with ONLY one tool name or FINISH.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )
    action = response.choices[0].message.content.strip()
    if action in tool_names:
        return action
    return "FINISH"