import streamlit as st
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="Manna Glass AI Bot", layout="wide")

st.title("Manna Glass AI Bot")
st.write("Ask anything about suppliers, shipments, prices, or documents.")

user_question = st.text_area("Ask your question here:", height=150)

if st.button("Send"):
    if user_question.strip():
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional business assistant for Manna Glass Corporation. Answer clearly and professionally."
                    },
                    {
                        "role": "user",
                        "content": user_question
                    }
                ]
            )

            st.subheader("Bot Reply")
            st.write(response.choices[0].message.content)
    else:
        st.warning("Please enter a question first.")