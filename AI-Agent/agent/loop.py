from agent.state import (
    create_state,
    add_action,
    record_observation,
    increment_step,
    has_reached_max_steps,
    set_final_answer,
)


async def run_agent_loop(
    user_request,
    planner,
    execute_action,
    format_answer,
    tools,
    client,
    max_steps=5,
):
    state = create_state(user_request, max_steps=max_steps)

    while not has_reached_max_steps(state):
        action = planner(state, tools)
        print("Planner chose:", action)

        if action == "FINISH":
            break

        add_action(state, action)
        observation = await execute_action(action, state, client)
        print("Observation:", observation)
        record_observation(state, action, observation)
        increment_step(state)

    final_answer = format_answer(state)
    set_final_answer(state, final_answer)
    return state
