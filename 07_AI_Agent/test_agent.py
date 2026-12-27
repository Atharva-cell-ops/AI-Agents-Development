from state import *
state = create_state(
    "Generate a password and tell me the current time."
)
print("Intial State")
print(state)
add_action(state, "generate_password")
record_observation(
    state, 
    "generate_password",
    "Password:G#8Ldn@34" 
)
increment_step(state)

print("\n State After One iteration")
print(state)

set_final_answer(
    state,
    "Password: G#8Ldn@34\n Current Time: 10:45 AM"
)
print("\n Final State")
print(state)