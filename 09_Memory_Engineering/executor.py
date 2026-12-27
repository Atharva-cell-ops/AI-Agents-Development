from pathlib import Path
import sys

MCP_DIR = Path(__file__).resolve().parent.parent / "06_MCP_Server"
if str(MCP_DIR) not in sys.path:
    sys.path.append(str(MCP_DIR))

from mcp_client import execute_tool


async def execute_action(action, state, client):
    result = await execute_tool(client, action)

    if hasattr(result, "content") and result.content:
        return result.content[0].text
    return str(result)
