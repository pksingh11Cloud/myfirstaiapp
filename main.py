import streamlit as st

st.header("Tweet Generator")

st.subheader("Enter a topic to generate a tweet:")
topic = st.text_input("Topic")
number = st.number_input("Number of tweets to generate", min_value=1, max_value=10, value=1)

import os
os.environ['GOOGLE_API_KEY']  = "AIzaSyDeJdQNdOC3ymIgmdbKhrgkNzxY3HhDfrg"
# Using Google Models (Gemini Pro)
from langchain_google_genai import ChatGoogleGenerativeAI

# Initialize Google's Gemini model
gemini_model = ChatGoogleGenerativeAI(model = "gemini-2.5-flash")

from langchain_core.prompts import PromptTemplate

# Create prompt template for generating tweets

tweet_template = "Give me {number} tweets on {topic}"

tweet_prompt = PromptTemplate(template = tweet_template, input_variables = ['number', 'topic'])

from langchain_core.prompts import ChatPromptTemplate


# Create LLM chain using the prompt template and model
tweet_chain = tweet_prompt | gemini_model
response = tweet_chain.invoke({"number": number, "topic": topic})

if st.button("Generate"):
    # Placeholder for tweet generation logic
    st.write(response.content)
    # Here you would call your tweet generation function and display the results