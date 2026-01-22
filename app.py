import streamlit as st
from openai import OpenAI
import os

# ---- CONFIG ----
st.set_page_config(page_title="AskMeAI", layout="centered")

st.title("🎓 AskMeAI – Your College Buddy")
st.write("Ask anything related to your studies. Clear concepts. No spoon-feeding.")

# ---- API KEY ----
if "OPENAI_API_KEY" not in st.secrets:
    st.warning("Set your OpenAI API key in Streamlit secrets.")
    st.stop()

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# ---- CHAT HISTORY ----
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a strict but helpful college mentor. Explain concepts clearly, encourage thinking, do not directly give final answers."}
    ]

# ---- USER INPUT ----
user_input = st.chat_input("Ask your question here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=st.session_state.messages
    )

    reply = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": reply})

# ---- DISPLAY CHAT ----
for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
