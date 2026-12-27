from openai import OpenAI
from dotenv import load_dotenv
import os
import asyncio

from mcp_client import (
    connect,
    disconnect,
    discover_tools
)

from agent.planner import planner
from agent.executor import execute_action
from agent.loop import run_agent_loop

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


def format_answer(state):
    prompt = f"""
    The user asked:
    {state["user_request"]}

    The actions performed:
    {state["actions"]}

    Observations:
    {state["observations"]}

    Write a clear and helpful final answer.
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content.strip()


async def main():
    mcp_client = await connect()
    try:
        tools = await discover_tools(mcp_client)
        user_request = input("You : ")
        state = await run_agent_loop(
            user_request,
            planner,
            execute_action,
            format_answer,
            tools,
            mcp_client,
        )
        print("AI :", state["Final_answer"])
    finally:
        await disconnect(mcp_client)


if __name__ == "__main__":
    asyncio.run(main())
