# streamlit_chatbot.py
import streamlit as st
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient, load_mcp_tools

# Helper to run async inside Streamlit
def run_async(coro):
    return asyncio.run(coro)

async def get_weather(city):
    client = MultiServerMCPClient({
        "weather": {
            "transport": "stdio",
            "command": "python",
            "args": ["weather.py"]
        }
    })

    async with client.session("weather") as session:
        tools = await load_mcp_tools(session)
        tool = tools[0]  # first tool (get_weather)
        result = await tool.ainvoke({"location": city})
        return result

# --- Streamlit Chat UI ---
st.set_page_config(page_title="🌍 Weather Chatbot", page_icon="⛅", layout="centered")
st.title("🌍 Weather Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display past messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if user_input := st.chat_input("Enter a city name..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Bot response
    with st.chat_message("assistant"):
        with st.spinner("Fetching weather..."):
            try:
                reply = run_async(get_weather(user_input))
            except Exception as e:
                reply = f"⚠️ Error: {e}"
        st.markdown(reply)

    # Save bot reply
    st.session_state.messages.append({"role": "assistant", "content": reply})
