from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

VALID_TOOLS = {
    "get_current_time",
    "roll_dice",
    "generate_password",
    "read_text_file",
    "none",
}


def choose_tools(user_request):
    """Ask the LLM which tool (if any) best handles the user's request."""
    planner_prompt = f"""
You are an AI planner. Choose the single best tool for the user's request.

Available tools:
- get_current_time: get the current date or time
- roll_dice: roll a 6-sided dice / get a random number from 1 to 6
- generate_password: generate a secure random password
- read_text_file: read a .txt document (for example python.txt, mysql.txt, weather.txt, machine_learning.txt)
- none: answer directly with general AI knowledge (no tool needed)

User request: "{user_request}"

Reply with ONLY the exact tool name from the list above. Do not explain.
"""

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "system", "content": "Respond with only one tool name from the provided list."},
            {"role": "user", "content": planner_prompt},
        ],
    )

    choice = response.choices[0].message.content.strip().lower()
    for tool_name in VALID_TOOLS:
        if tool_name in choice:
            return tool_name
    return "none"
