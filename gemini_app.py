import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

# Load environment variables from .env file
load_dotenv()

# Initialize the Google Gemini API client (LLM)
gemini_client = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",  # <-- normal hyphens!
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0
)

# Define a prompt template for the chatbot
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that answers questions about the world."),
    ("human", "{question}")
])

st.title("LangChain + Google Gemini Chatbot")

# Create a text input for the user to ask a question
user_question = st.text_input("Ask a question about the world:")    
if user_question:
    output_parser=StrOutputParser()

    chain=prompt|gemini_client|output_parser   
    st.write(chain.invoke({'question':user_question})) 
