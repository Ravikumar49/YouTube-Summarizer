from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from tools import get_transcript, summarize, answer_question
import os
from dotenv import load_dotenv

load_dotenv()

# ---- Tools ----

@tool
def summarize_video(url: str) -> str:
    """Summarizes a YouTube video given its URL.
    Use this when the user wants a summary or overview of a video."""
    transcript = get_transcript(url)
    return summarize(transcript)

@tool
def ask_video(input: str) -> str:
    """Answers a specific question about a YouTube video.
    Input must be in this format: 'URL | your question here'
    Use this when the user asks something specific about a video."""
    url, question = input.split(" | ")
    return answer_question(url.strip(), question.strip())

# ---- LLM ----

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

# ---- Agent ----

tools = [summarize_video, ask_video]
agent_executor = create_react_agent(llm, tools)

# ---- Test ----

if __name__ == "__main__":
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

    print("\n--- TEST 1: Summarize ---")
    result = agent_executor.invoke({
        "messages": [("human", f"Summarize this video for me: {url}")]
    })
    print(result["messages"][-1].content)

    print("\n--- TEST 2: Ask a question ---")
    result = agent_executor.invoke({
        "messages": [("human", f"What does the speaker promise in this video? {url}")]
    })
    print(result["messages"][-1].content)