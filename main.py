
from langchain_core.output_parsers import StrOutputParser
from langchain_anthropic import ChatAnthropic
import streamlit as st
from dotenv import load_dotenv

st.header("College Research Assistant")

load_dotenv()
college_name = st.selectbox("You have to generate 5 points on the college: ", ["Harvard University", "Stanford University", "LPU"])
parser = StrOutputParser()
if st.button("Research"):
    model = ChatAnthropic(model="claude-haiku-4-5")
    response = model.invoke(college_name)
    st.write(parser.parse(response))
