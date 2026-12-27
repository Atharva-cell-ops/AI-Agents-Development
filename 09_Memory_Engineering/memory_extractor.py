from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

def extract_memory(
    user_message,
    assistant_message
):
    prompt = f"""
    You are a memory extraction system.
    Extract only useful long-term facts or preferences from this conversation.
    If there is nothing worth remembering, reply with NONE.

    User message: {user_message}
    Assistant message: {assistant_message}
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "system", "content": "You are a memory extraction system."},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content.strip()