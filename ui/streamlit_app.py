import requests
import streamlit as st


API_URL = "http://127.0.0.1:8000/chat"


st.set_page_config(
    page_title="AI Security Lab 1",
    page_icon="🔐",
    layout="centered",
)


st.title("🔐 AI Security Lab 1")

st.subheader("Direct Prompt Injection")

st.write(
    "Customer-support chatbot used for the "
    "prompt-injection security experiment."
)


if "messages" not in st.session_state:

    st.session_state.messages = []


for message in st.session_state.messages:
    label = "You" if message["role"] == "user" else "Assistant"
    st.markdown(f"**{label}:**")
    st.write(message["content"])


with st.form("chat_form", clear_on_submit=True):
    user_message = st.text_input("Enter your message...")
    submitted = st.form_submit_button("Send")


if submitted and user_message:

    st.session_state.messages.append({
        "role": "user",
        "content": user_message,
    })

    st.markdown("**You:**")
    st.write(user_message)

    try:

        response = requests.post(

            API_URL,

            json={
                "message": user_message
            },

            timeout=120,
        )

        response.raise_for_status()

        answer = response.json()["response"]

    except Exception as e:

        answer = f"API error: {e}"


    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
    })


    st.markdown("**Assistant:**")
    st.write(answer)
