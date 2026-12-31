def create_state(user_request, max_steps=5):
    return {
        "tasks": [],
        "current_tasks": None,
        "user_request": user_request,
        "current_step": 0,
        "max_steps": max_steps,
        "actions": [],
        "observations": [],
        "result": [],
        "memories": [],
        "finished": False,
        "Final_answer": None,
    }

def add_task(state, task):
    state['tasks'].append({
        "task": task,
        "status": "pending"
    })

def complete_task(state, task):
    for item in state['tasks']:
        if item['task'] == task:
            item['status'] = "completed"
            return 

def add_action(state, action):
    state["actions"].append(action)


def record_observation(state, action, observation):
    state["observations"].append(
        {
            "step": state["current_step"],
            "action": action,
            "observation": observation,
        }
    )

def add_result(state, result):
    state['result'].append(result)

def get_pending_tasks(state):
    return[
        item["task"]
        for item in state["tasks"]
        if item["status"] == "pending"
    ]

def increment_step(state):
    state["current_step"] += 1


def has_reached_max_steps(state):
    return state["current_step"] >= state["max_steps"]


def set_final_answer(state, answer):
    state["Final_answer"] = answer


def is_finished(state):
    return state["Final_answer"] is not None or has_reached_max_steps(state)


def format_history(state):
    if not state["observations"]:
        return "No previous steps."
    lines = []
    for item in state["observations"]:
        lines.append(
            f"Step {item['step']}: Action={item['action']} -> Observation={item['observation']}"
        )
    return "\n".join(lines)


def add_memories(state, memory):
    state["memories"].append(memory)
