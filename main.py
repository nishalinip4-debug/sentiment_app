import streamlit as st
from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

st.title("😊 Sentiment Analysis App")

text = st.text_area("Enter your text:")

if st.button("Analyze Sentiment"):
    if text.strip() == "":
        st.warning("Please enter text")
    else:
        prompt = f"""
        Tell if this text is Positive, Negative, or Neutral.
        Answer only one word.

        Text: {text}
        """

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
        )

        result = response.choices[0].message.content
        st.success(f"Sentiment: {result}")



