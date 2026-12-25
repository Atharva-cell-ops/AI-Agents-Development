import asyncio
from pathlib import Path
from fastmcp import Client
async def connect():
    """
    connect to the MCP Server.
    
    """
    server_path = Path(__file__).resolve().parent / "server.py"
    client = Client(server_path)
    await client.__aenter__()
    print("Connected to the MCP server")
    return client

async def disconnect(client):
    """ Close he MCP connections """

    await client.__aexit__(
        None,
        None,
        None
    )

async def discover_tools(client):
    """ Retrieve all tools from the server """
    tools = await client.list_tools()
    return tools

async def execute_tool(
    client,
    tool_name,
    arguments = None
):
    """Execute the tool."""
    if arguments is None:
        arguments = {}
    result = await client.call_tool(
        tool_name,
        arguments
    )
    return result

async def main():
    client = await connect()
    try:
        tools = await discover_tools(client)
        print("Available tools:", [tool.name for tool in tools])

        result = await execute_tool(client, "roll_dice")
        print("roll_dice result:", result)
    finally:
        await disconnect(client)


if __name__ == "__main__":
    asyncio.run(main())