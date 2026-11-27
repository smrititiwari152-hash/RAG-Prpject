import streamlit as st
from groq import Groq


# =========================================================
# 1. GROQ API KEY
# =========================================================

# 👇 PUT YOUR GROQ API KEY HERE
GROQ_API_KEY = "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"


# =========================================================
# 2. GROQ CLIENT
# =========================================================

client = Groq(api_key=GROQ_API_KEY)


# =========================================================
# 3. STREAMLIT PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)


# =========================================================
# 4. TITLE
# =========================================================

st.title("🤖 AI Chatbot")
st.write("Ask me anything!")


# =========================================================
# 5. CHAT HISTORY
# =========================================================

# Session state browser refresh ke bina chat history
# ko maintain karta hai.

if "messages" not in st.session_state:
    st.session_state.messages = []


# =========================================================
# 6. DISPLAY OLD MESSAGES
# =========================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# =========================================================
# 7. USER INPUT
# =========================================================

prompt = st.chat_input("Type your message...")


if prompt:

    # -----------------------------------------------------
    # User ka message screen par show karo
    # -----------------------------------------------------

    with st.chat_message("user"):
        st.markdown(prompt)

    # Chat history mein user message save karo
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })


    # -----------------------------------------------------
    # GROQ API ko message bhejo
    # -----------------------------------------------------

    try:

        response = client.chat.completions.create(

            # Fast and powerful Groq model
            model="openai/gpt-oss-120b",

            # Previous chat history bhi API ko bhej rahe hain
            messages=st.session_state.messages,

            # Maximum response length
            max_tokens=1024,

            # Creativity
            temperature=0.7
        )


        # -------------------------------------------------
        # AI ka response
        # -------------------------------------------------

        answer = response.choices[0].message.content


        # AI response screen par show karo
        with st.chat_message("assistant"):
            st.markdown(answer)


        # AI response chat history mein save karo
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


    except Exception as e:

        st.error(f"Error: {e}")