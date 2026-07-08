from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

user_input = input("Enter your topic: ")
number_of_jokes = int(input("Enter the number of jokes you want: "))

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a witty comedian."),
        ("human", "Generate {number_of_jokes} jokes on the topic: {user_input}")
    ]
)

model = ChatOpenAI(model="gpt-4.1-mini")

parser = StrOutputParser()

chain = prompt | model | parser
response = chain.invoke(
    {
        "user_input": user_input,
        "number_of_jokes": number_of_jokes
    }
)
print(response)