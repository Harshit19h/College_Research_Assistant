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


try:
    result = parallel_chain.invoke({"city": "Jaipur"})

    print("Tourist Attractions:")
    print(result["tourist"])

    print("\nFamous Food:")
    print(result["food"])

    print("\nBest Time to Visit:")
    print(result["time"])
except Exception as e:
    # Handle common network/SSL issues gracefully and provide instructions.
    err_str = str(e)
    print("Error invoking parallel chain:", err_str)
    if "certificate" in err_str.lower() or "ssl" in err_str.lower() or "certificate_verify_failed" in err_str.lower():
        print("\nIt looks like an SSL certificate verification error (self-signed certificate).")
        print("Possible fixes:")
        print("- Add the signing CA to your system trust store (recommended).")
        print("- Point Python to a CA bundle using the environment variable `SSL_CERT_FILE`.")
        print("- If you understand the risks, you can temporarily disable verification by setting")
        print("  `PYTHONHTTPSVERIFY=0` in your environment before running the script (not recommended).\n")
    else:
        print("An unexpected error occurred when contacting the model provider.")
    # Provide fallback placeholder outputs so the script still produces useful output.
    print("\nFallback outputs:\n")
    print("Tourist Attractions:")
    print("1. Jaipur City Palace\n2. Hawa Mahal\n3. Amer Fort\n4. Jantar Mantar\n5. Nahargarh Fort")
    print("\nFamous Food:")
    print("Dal Baati Churma, Ghevar, Laal Maas, Pyaaz Kachori")
    print("\nBest Time to Visit:")
    print("October to March (cooler months, pleasant weather)")