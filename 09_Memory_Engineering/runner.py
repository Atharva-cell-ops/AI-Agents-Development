import asyncio
from pathlib import Path
import sys

MCP_DIR = Path(__file__).resolve().parent.parent / "06_MCP_Server"
if str(MCP_DIR) not in sys.path:
    sys.path.append(str(MCP_DIR))

from mcp_client import (
    connect,
    disconnect,
    discover_tools,
)

from planner import planner
from executor import execute_action
from loop import run_agent_loop
from answer import format_answer
from memory import create_database

create_database()


async def main():
    client = await connect()
    try:
        tools = await discover_tools(client)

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
            client,
        )

        print("\nFinal Answer")
        print(state["Final_answer"])
    finally:
        await disconnect(client)


if __name__ == "__main__":
    asyncio.run(main())
