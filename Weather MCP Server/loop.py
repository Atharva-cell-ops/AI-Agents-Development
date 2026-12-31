from memory import search_semantic_memories, save_memory
from state import *
from memory_extractor import extract_memory


async def run_agent_loop(
    user_request,
    planner,
    execute_action,
    format_answer,
    tools,
    tool_registry,
    max_steps=5,
):
    state = create_state(user_request, max_steps=max_steps)

    memories = search_semantic_memories(user_request, top_key=3)
    for memory in memories:
        add_memories(state, memory)

    while not has_reached_max_steps(state):
        action = planner(state, tools)
        print("Planner chose:", action)

        if action == "FINISH":
            break

        add_action(state, action)
        observation = await execute_action(action, state, tool_registry)
        print("Observation:", observation)
        record_observation(state, action, observation)
        increment_step(state)

    final_answer = format_answer(state)
    set_final_answer(state, final_answer)

    extracted = extract_memory(user_request, final_answer)
    if extracted.upper() != "NONE":
        save_memory(user_request, extracted)

    return state
