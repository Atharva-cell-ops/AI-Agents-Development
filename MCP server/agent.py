import asyncio
import os
from dotenv import load_dotenv
from openai import OpenAI

from mcp_client import (
    connect,
    disconnect,
    discover_tools,
    execute_tool,
)

load_dotenv()

openai_client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)


def build_tool_descriptions(tools):
    descriptions = ""
    for tool in tools:
        descriptions += f"""
Tool: {tool.name}
Description: {tool.description}
"""
    return descriptions


def choose_tool(user_request, tools):
    tool_names = [tool.name for tool in tools]
    descriptions = build_tool_descriptions(tools)

    planner_prompt = f"""
You are an AI planner. Choose the single best tool for the user's request.

Available tools:
{descriptions}
- none: answer directly without using a tool

User request: "{user_request}"

Reply with ONLY the exact tool name from the list above (or "none"). Do not explain.
"""

    response = openai_client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": "Respond with only one exact tool name from the list, or 'none'.",
            },
            {"role": "user", "content": planner_prompt},
        ],
    )

    choice = response.choices[0].message.content.strip().lower()
    for name in tool_names:
        if name.lower() in choice:
            return name
    return "none"


async def main():
    mcp_client = await connect()
    try:
        tools = await discover_tools(mcp_client)
        print()
        print("Available Tools")
        print("---------")
        for tool in tools:
            print(tool.name)
        print("\nType 'quit' to exit.\n")

        messages = [
            {"role": "system", "content": "You are a helpful AI assistant."}
        ]

        while True:
            user_input = input("You : ").strip()
            if not user_input:
                continue
            if user_input.lower() == "quit":
                print("\nAI  : Goodbye!")
                break

            selected_tool = choose_tool(user_input, tools)
            print(f"[Planner choose: {selected_tool}]")

            if selected_tool != "none":
                result = await execute_tool(mcp_client, selected_tool)
                print(f"\nAI  : {result.content[0].text}\n")
            else:
                messages.append({"role": "user", "content": user_input})
                response = openai_client.chat.completions.create(
                    model=os.getenv("MODEL"),
                    messages=messages,
                )
                ai_reply = response.choices[0].message.content
                print(f"\nAI  : {ai_reply}\n")
                messages.append({"role": "assistant", "content": ai_reply})
    finally:
        await disconnect(mcp_client)


if __name__ == "__main__":
    asyncio.run(main())