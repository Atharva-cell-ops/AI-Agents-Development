from fastmcp import FastMCP

mcp = FastMCP("Weather Server")


@mcp.tool()
def get_weather(city: str):
    """Return the weather for a given city."""
    weather_data = {
        "delhi": "Sunny, 34°C",
        "mumbai": "Humid, 31°C",
        "london": "Cloudy, 16°C",
        "new york": "Clear, 22°C",
    }
    return weather_data.get(
        city.strip().lower(),
        f"Weather data for '{city}' is not available.",
    )


@mcp.prompt()
def weather_report(city: str):
    """Create a prompt for a concise weather report."""
    return f"""
Create a concise weather report for {city}.
Include:
1. Current weather
2. Temperature and conditions
3. Practical advice (what to wear or carry)
"""


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host = "127.0.0.1",
        port = 8000
    )