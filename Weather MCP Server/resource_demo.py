import asyncio
from pathlib import Path
from fastmcp import Client


async def main():
    server_path = Path(__file__).resolve().parent / "server.py"
    client = Client(server_path)
    await client.__aenter__()

    try:
        resources = await client.list_resources()
        print("Available Resources:")
        for resource in resources:
            print(f"- {resource.uri} ({resource.name})")

        prompts = await client.list_prompts()
        print("\nAvailable Prompts:")
        for prompt in prompts:
            print(f"- {prompt.name}: {prompt.description}")

        if prompts:
            result = await client.get_prompt("weather_report", {"city": "Delhi"})
            print("\nPrompt Output (weather_report for Delhi):")
            print(result.messages[0].content.text)
    finally:
        await client.__aexit__(None, None, None)


if __name__ == "__main__":
    asyncio.run(main())
