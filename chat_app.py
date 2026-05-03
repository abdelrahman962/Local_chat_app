import random
import streamlit as st


# Page setup
st.set_page_config(page_title="Chat App",layout="centered")

st.title("Local Chat App")
st.write("What are you working on?")
# Keep chat history across reruns
if "messages" not in st.session_state:
    st.session_state.messages=[]

# Generate a simple reply based on the user's input
def generated_response(inp):
    inp = inp.lower()

    greetings = ["hello", "hi", "hey"]
    questions = ["when", "why", "where", "how", "what"]

    if any(word in inp for word in greetings):
        return random.choice([
            "Hello! How can I help you?",
            "Hey there 👋",
            "Hi! What’s on your mind?"
        ])

    elif any(word in inp for word in questions):
        return random.choice([
            "That's an interesting question!",
            "Let me think about that 🤔",
            "Good question! I'm just a simple bot though 😄",
            "I’ll try my best to answer that!"
        ])

    elif "bye" in inp:
        return "Goodbye! Thanks for chatting 👋"

    else:
        return random.choice([
            "Can you tell me more about that?",
            "That sounds interesting!",
            "I see what you mean.",
            f"You said: '{inp}'"
        ])


# Show previous messages first so the conversation stays visible
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])



inp = st.chat_input("Ask anything.")


if inp:
    # Save and display the user's message
    st.session_state.messages.append({
        "role": "user",
        "content": inp
    })

    with st.chat_message("user"):
        st.write(inp)

    response = generated_response(inp)
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    # Show the assistant's reply immediately
    with st.chat_message("assistant"):
        st.write(response)