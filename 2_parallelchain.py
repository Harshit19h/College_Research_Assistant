from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAI(model="gpt-4.1-mini")


parser = StrOutputParser()


tourist_prompt = PromptTemplate.from_template(
    "Tell me about the tourist attractions in {city}."
)

food_prompt = PromptTemplate.from_template(
    "Tell me about the famous food of {city}."
)

time_prompt = PromptTemplate.from_template(
    "What is the best time to visit {city}?"
)

tourist_chain = tourist_prompt | model | parser
food_chain = food_prompt | model | parser
time_chain = time_prompt | model | parser


parallel_chain = RunnableParallel(
    tourist=tourist_chain,
    food=food_chain,
    time=time_chain
)


result = parallel_chain.invoke({"city": "Jaipur"})

print("Tourist Attractions:")
print(result["tourist"])

print("\nFamous Food:")
print(result["food"])

print("\nBest Time to Visit:")
print(result["time"])