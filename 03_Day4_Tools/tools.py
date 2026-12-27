from datetime import datetime
import random

def get_current_time():
    """Return the current date and time."""

    return datetime.now().strftime("%d-%m-%y %I:%M:%S %p")

def roll_dice():
    """Return a random number between 1 and 6."""

    return random.randint(1, 6)

import secret
import string
