import asyncio
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR / "07_AI_Agent"))
sys.path.append(str(ROOT_DIR / "06_MCP_Server"))

from mcp_client import (
    connect,
    disconnect,
    discover_tools
)

from agent.planner import planner
from agent.executor import execute_action
from agent.loop import run_agent_loop
from answer import format_answer

async def main():
    client = await connect()

    tools = await discover_tools(client)

    print("\n Avaliable Tools")
    
    for tool in tools:
        print(tool.name)

    user_request = input("\n User: ")

    state = await run_agent_loop(
        user_request,
        planner,
        execute_action,
        format_answer,
        tools,
        client,
    )

    print("\n Final Answer")
    print(state["Final_answer"])

    await disconnect(client)

if __name__ == "__main__":
    asyncio.run(main())