from langchain_core.prompts import ChatPromptTemplate

# Simple, safe rendering without requiring model or advanced Prompt API calls.
domain = "Artificial Intelligence"
user_input = "What is Artificial Intelligence?"

system_msg = f"You are a helpful {domain} expert."
human_msg = f"Tell me about {user_input}"

print(system_msg)
print(human_msg)