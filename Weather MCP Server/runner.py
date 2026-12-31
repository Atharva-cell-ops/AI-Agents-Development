import asyncio

from mcp_manager import create_tool_registry, close_all
from planner import planner
from executor import execute_action
from loop import run_agent_loop
from answer import format_answer
from memory import create_database

create_database()

SERVERS = [
    "Weather MCP Server/server.py",
    "https://127.0.0.1:8000/mcp",
]


async def main():
    clients, tool_registry = await create_tool_registry(SERVERS)
    try:
        tools = [entry["tool"] for entry in tool_registry.values()]

        print("\nAvailable Tools")
        for tool in tools:
            print(tool.name)

        user_request = input("\nUser: ")

        state = await run_agent_loop(
            user_request,
            planner,
            execute_action,
            format_answer,
            tools,
            tool_registry,
        )

        print("\nFinal Answer")
        print(state["Final_answer"])
    finally:
        await close_all(clients)


if __name__ == "__main__":
    asyncio.run(main())
