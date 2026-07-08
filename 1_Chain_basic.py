from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()


prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful AI assistant."),
        ("human", "{question}")
    ]
)


model = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)


parser = StrOutputParser()

chain = prompt | model | parser


response = chain.invoke(
    {
        "question": "Explain Artificial Intelligence in simple words."
    }
)


print(response)