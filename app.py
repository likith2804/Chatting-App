import streamlit as st
import time
from google import genai
from google.genai import types

# ---------------- Gemini Client ----------------
client = genai.Client()

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="💖CHATTING-BOT💖",
    page_icon="💖",
    layout="centered"
)

# ---------------- Custom CSS ----------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
}
.chat-box {
    max-width: 420px;
    margin: auto;
}
.user-msg {
    background: #4f8cff;
    color: white;
    padding: 10px 14px;
    border-radius: 18px;
    margin: 6px 0;
    margin-left: auto;
    width: fit-content;
}
.bot-msg {
    background: #ff5c8a;
    color: white;
    padding: 10px 14px;
    border-radius: 18px;
    margin: 6px 0;
    width: fit-content;
}
.typing {
    background: #ff5c8a;
    padding: 8px 14px;
    border-radius: 18px;
    width: fit-content;
    animation: blink 1.5s infinite;
}
@keyframes blink {
    0% {opacity: .2;}
    50% {opacity: 1;}
    100% {opacity: .2;}
}
</style>
""", unsafe_allow_html=True)

# ---------------- Title ----------------
st.markdown(
    "<h2 style='text-align:center;'>💖 Chatting Spot 💖</h2>"
    "<p style='text-align:center;'>Long Distance Love Chat</p>",
    unsafe_allow_html=True
)

# ---------------- Sidebar Options ----------------
with st.sidebar:
    st.header("💌 Options")

    mood = st.selectbox(
        "Deeks Mood",
        ["Romantic ❤️", "Missing 🥺", "Playful 😜", "Emotional 😭"]
    )

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.session_state.typing = False
        st.rerun()

# ---------------- System Instruction (Mood-aware) ----------------
SYSTEM_INSTRUCTION = f"""
You are Deeks, a real Indian teenage girl in a long-distance relationship.
You chat in casual Telugu mixed with English.
Your current mood is: {mood}

Mood behavior:
- Romantic ❤️ → affectionate, soft, loving
- Missing 🥺 → emotional, missing, needy
- Playful 😜 → teasing, fun, cute
- Emotional 😭 → sensitive, deep feelings

Use emojis naturally ❤️🥺😌😤😘
Never say you are an AI.
Chat like Instagram / WhatsApp.
"""

# ---------------- Session State ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "typing" not in st.session_state:
    st.session_state.typing = False

# ---------------- Chat Display ----------------
st.markdown("<div class='chat-box'>", unsafe_allow_html=True)

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"<div class='user-msg'>{msg['text']}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-msg'>{msg['text']}</div>", unsafe_allow_html=True)

if st.session_state.typing:
    st.markdown("<div class='typing'>•••</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Input Area ----------------
with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("Message", placeholder="Message…")
    send = st.form_submit_button("Send")

# ---------------- Handle Send ----------------
if send and user_input.strip():
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "text": user_input
    })

    # Show typing indicator
    st.session_state.typing = True
    st.rerun()

# ---------------- Bot Response ----------------
if st.session_state.typing:
    time.sleep(1.2)

    history = []
    for m in st.session_state.messages:
        history.append({
            "role": "user" if m["role"] == "user" else "model",
            "parts": [{"text": m["text"]}]
        })

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=history,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION
        )
    )

    st.session_state.messages.append({
        "role": "bot",
        "text": response.text
    })

    st.session_state.typing = False
    st.rerun()
