from langchain_ollama import ChatOllama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Creating prompt
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please respond to the user's question."),
        ("user", "Question: {question}")
    ]
)

# Streamlit UI
st.title("My GPT Uddesh")
input_text = st.text_input("Ask your question")

# Load Ollama model
llm = ChatOllama(model="gemma2:latest")

# Output parser
output_parser = StrOutputParser()

# Chain
chain = prompt | llm | output_parser

# Input validation
if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)