from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.prompts import ChatPromptTemplate

import streamlit as st
import os

os.environ['GOOGLE_API_KEY']  = "AIzaSyDeJdQNdOC3ymIgmdbKhrgkNzxY3HhDfrg"

st.header("Tweet Generator")
st.subheader("Enter a topic to generate a tweet:")

topic = st.text_input("Topic")
number = st.number_input("Number of tweets to generate", min_value=1, max_value=10, value=1)

# Initialize Google's Gemini model
gemini_model = ChatGoogleGenerativeAI(model = "gemini-2.5-flash")

# Create prompt template for generating tweets
tweet_template = "Give me {number} tweets on {topic}"

tweet_prompt = PromptTemplate(template = tweet_template, input_variables = ['number', 'topic'])


# Create LLM chain using the prompt template and model
tweet_chain = tweet_prompt | gemini_model
response = tweet_chain.invoke({"number": number, "topic": topic})

if st.button("Generate"):
    # Placeholder for tweet generation logic
    st.write(response.content)

    # Here you would call your tweet generation function and display the results
