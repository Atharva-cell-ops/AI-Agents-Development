from memory_extractor import extract_memory

memory = extract_memory(
    "I am learning Newton's law.",
    "Great! Let me know if you want examples of Newton's three laws of motion.",
)

print("Extracted Memory:")
print(memory)