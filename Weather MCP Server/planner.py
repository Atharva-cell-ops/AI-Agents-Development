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
        Input Schema:
        {tool.input_schema}
        """
    return descriptions


def planner(state, tools):
    tool_descriptions = build_tool_description(tools)

    tool_names = [tool.name for tool in tools]
    prompt = f"""
    You are an AI planner.
    Your job is to select the next task
    and the best tool to complete it.
    Available Tools:
    {tool_descriptions}
    Or reply FINISH if you have enough information to answer.
    User Request:
    {state["user_request"]}
    Relevant Memories:
    {state["memories"]}
    Tasks:
    {state["tasks"]}
    Reply with ONLY one exact tool name or FINISH.
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": "Respond with ONLY one exact tool name or FINISH."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    action = response.choices[0].message.content.strip()
    if action in tool_names:
        return action
    return "FINISH"