from openai import OpenAI
from dotenv import load_dotenv
import os
from research_agent import research
from coding_agent import write_code
from reviewer_agent import review
from state import create_state

load_dotenv()

MAX_REVISIONS = 3

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def choose_worker(state):
    prompt = f""" You are the Manager agent.
    Your job is to decide which worker should act NEXT.
    Original Task:
    {state["task"]}
    Research:
    {state["research"]}
    Code:
    {state["code"]}
    Review:
    {state["review"]}
    History:
    {state["history"]}
    Revision Count:
    {state["revision_count"]}
    Maximum Revisions:
    {MAX_REVISIONS}
    Available workers:
    - research
    - coding
    - reviewer
    - FINISH

    Reply with ONLY one word: research, coding, reviewer, or FINISH.
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "system", "content": "Reply with only: research, coding, reviewer, or FINISH."},
            {"role": "user", "content": prompt},
        ],
    )
    decision = response.choices[0].message.content.strip().lower()
    for worker in ("research", "coding", "reviewer"):
        if worker in decision:
            return worker
    return "FINISH"


def run_manager(task, max_steps=6):
    state = create_state(task)

    for _ in range(max_steps):
        worker = choose_worker(state)
        print(f"\nManager selected: {worker}")

        if worker == "research":
            state["research"] = research(state["task"])
            state["history"].append("research")
        elif worker == "coding":
            feedback = ""
            if isinstance(state["review"], dict) and state["review"].get("status") == "needs_revision":
                feedback = state["review"].get("feedback", "")
            state["code"] = write_code(state["task"], state["research"], feedback)
            state["history"].append("coding")
        elif worker == "reviewer":
            state["review"] = review(state["task"], state["code"])
            state["history"].append("reviewer")
            if state["review"].get("status") == "approved":
                print("\nReview status: approved")
                break
            else:
                state["revision_count"] += 1
                print(f"\nReview status: needs_revision ({state['revision_count']}/{MAX_REVISIONS})")
                if state["revision_count"] >= MAX_REVISIONS:
                    print("\nMaximum revisions reached. Stopping.")
                    break
        elif worker == "FINISH":
            break

    return state


if __name__ == "__main__":
    user_task = input("Enter a task: ").strip()
    if user_task:
        run_manager(user_task)
