import streamlit as st
from openai import OpenAI
from read_emails import get_latest_emails

OPENAI_API_KEY = "YOUR_API_KEY"

client = OpenAI(api_key=OPENAI_API_KEY)

st.set_page_config(page_title="Manna Glass AI Bot", layout="wide")

st.title("Manna Glass AI Bot")
st.write("Ask anything about recent emails, suppliers, shipments, prices, or documents.")

user_question = st.text_area("Ask your question here:", height=150)

if st.button("Send"):
    if user_question.strip():
        with st.spinner("Reading emails and thinking..."):
            emails = get_latest_emails(10)

            email_text = "\n\n".join(
                [
                    f"From: {email['from']}\nDate: {email['date']}\nSubject: {email['subject']}"
                    for email in emails
                ]
            )

            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional business assistant for Manna Glass Corporation. Answer only based on the provided email list. If the answer is not clear from the emails, say that clearly."
                    },
                    {
                        "role": "user",
                        "content": f"""
User question:
{user_question}

Recent emails:
{email_text}

Answer based only on these emails.
"""
                    }
                ]
            )

            answer = response.choices[0].message.content
            st.subheader("Bot Reply")
            st.write(answer)

            with st.expander("Recent emails used"):
                st.text(email_text)
    else:
        st.warning("Please enter a question first.")