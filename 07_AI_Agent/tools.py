from datetime import datetime
from pathlib import Path
import random
import secrets
import string


def get_current_time():
    """Return the current date and time."""
    return datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")


def roll_dice():
    """Return a random number between 1 and 6."""
    return f"You rolled {random.randint(1, 6)}"


def generate_password(length=12):
    """Generate a secure random password."""
    characters = string.ascii_letters + string.digits + string.punctuation
    return "".join(secrets.choice(characters) for _ in range(length))


def read_text_file(filename):
    """Read a text file from the workspace RAG folder or a given path."""
    path = Path(filename)
    if not path.exists():
        rag_path = Path(__file__).resolve().parent.parent / "05_RAG" / filename
        if rag_path.exists():
            path = rag_path
        else:
            return f"Error: File '{filename}' not found."
    return path.read_text(encoding="utf-8")


TOOLS = {
    "get_current_time": get_current_time,
    "roll_dice": roll_dice,
    "generate_password": generate_password,
    "read_text_file": read_text_file,
}
