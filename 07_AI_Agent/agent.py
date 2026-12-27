from openai import OpenAI
from dotenv import load_dotenv
import os
import re

from planner import choose_tools
from tools import TOOLS

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)


def extract_filename(text):
    """Extract a .txt filename from the user's request."""
    match = re.search(r"[\w.-]+\.txt", text)
    return match.group(0) if match else None


def run_agent():
    print("=" * 40)
    print("        Simple AI Agent")
    print("=" * 40)
    print("Type 'quit' to exit.\n")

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

        selected_tool = choose_tools(user_input)
        print(f"[Planner chose: {selected_tool}]")

        if selected_tool == "read_text_file":
            filename = extract_filename(user_input)
            if not filename:
                print("\nAI  : Please specify a .txt filename (e.g., python.txt).\n")
                continue
            tool_result = TOOLS["read_text_file"](filename)
            print(f"\nAI  :\n{tool_result}\n")
        elif selected_tool in TOOLS:
            tool_result = TOOLS[selected_tool]()
            print(f"\nAI  : {tool_result}\n")
        else:
            messages.append({"role": "user", "content": user_input})
            response = client.chat.completions.create(
                model=os.getenv("MODEL"),
                messages=messages,
            )
            ai_reply = response.choices[0].message.content
            print(f"\nAI  : {ai_reply}\n")
            messages.append({"role": "assistant", "content": ai_reply})


if __name__ == "__main__":
    run_agent()
