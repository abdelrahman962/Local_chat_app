# Local Chat App

This is a small Streamlit chat app I built for practice.

It keeps a chat history in the session and replies with simple rule-based responses. It is not connected to any external AI API, everything runs locally in the app.

## What it does

- Shows a chat-style interface using Streamlit
- Stores messages in `st.session_state`
- Gives different replies for greetings, question-style prompts, and "bye"
- Uses random response choices.

## Project file

- `chat_app.py` -> main Streamlit app



Install Streamlit with:

```bash
pip install streamlit
```

## How to run

From this project folder, run:

```bash
streamlit run chat_app.py
```

## Notes

- Chat history resets when the Streamlit session restarts.
- Responses are basic and rule-based by design, so this app is great as a starter project before adding a real model/API.
