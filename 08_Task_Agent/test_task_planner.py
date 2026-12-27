from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent / "07_AI_Agent" / "agent"))

from task_planner import decompose_task
from planner import planner
from state import create_state, add_task, get_pending_tasks


class Tool:
    def __init__(self, name, description):
        self.name = name
        self.description = description


tools = [
    Tool("current_time", "Return the current date and time."),
    Tool("roll_dice", "Roll a six-sided dice."),
    Tool("generate_password", "Generate a secure password."),
]

user_request = "Generate a password and tell me the current time."
state = create_state(user_request)

for task in decompose_task(user_request):
    add_task(state, task)

print("Tasks:")
for task in get_pending_tasks(state):
    print(task)

print("\nPlanner Decision:")
print(planner(state, tools))
