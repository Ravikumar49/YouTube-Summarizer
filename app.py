import streamlit as st
from agent import agent_executor

# ---- Page Config ----
st.set_page_config(
    page_title="YouTube Summarizer Agent",
    page_icon="🎬",
    layout="centered"
)

# ---- Header ----
st.title("🎬 YouTube Summarizer Agent")
st.caption("Paste a YouTube URL and ask anything about the video!")

# ---- Input ----
url = st.text_input("YouTube URL", placeholder="https://www.youtube.com/watch?v=...")

option = st.radio("What do you want to do?", ["Summarize the video", "Ask a question"])

question = None
if option == "Ask a question":
    question = st.text_input("Your question", placeholder="What is the main topic of this video?")

# ---- Button ----
if st.button("Go!", use_container_width=True):

    if not url:
        st.warning("Please enter a YouTube URL first.")

    else:
        with st.spinner("Agent is thinking..."):

            if option == "Summarize the video":
                user_message = f"Summarize this video for me: {url}"
            else:
                user_message = f"Answer this question: '{question}' about this video: {url}"

            result = agent_executor.invoke({
                "messages": [("human", user_message)]
            })
            output = result["messages"][-1].content

        st.success("Done!")
        st.markdown("### Result")
        st.write(output)