from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful {domain} expert."),
        ("human", "Tell me about {input}")
    ]
)

Chat_prompt = prompt.invoke(
    {
        "domain": "Artificial Intelligence",
        "input": "What is Artificial Intelligence?"
    }
)

print(Chat_prompt)