# 🎬 YouTube Summarizer Agent

An agentic AI application that autonomously summarizes YouTube videos and answers questions about them using LangChain, LangGraph, and Google Gemini.

## What it does
- Paste any YouTube URL and get a structured summary instantly
- Ask specific questions about the video content
- The agent autonomously decides which tool to use based on your request

## Tech Stack
- **LangChain + LangGraph** — Agent framework
- **Google Gemini 2.5 Flash** — LLM
- **YouTube Transcript API** — Transcript extraction
- **Streamlit** — Web UI

## Project Structure
youtube-summarizer-agent/
├── .env               # API keys
├── tools.py           # get_transcript, summarize, answer_question
├── agent.py           # LangChain agent setup
├── app.py             # Streamlit UI
└── requirements.txt

## Setup & Installation

1. Clone the repository
```bash
   git clone https://github.com/yourusername/youtube-summarizer-agent
   cd youtube-summarizer-agent
```

2. Install dependencies
```bash
   pip install -r requirements.txt
```

3. Create a `.env` file in the root folder

GEMINI_API_KEY=your_gemini_api_key_here

4. Run the app
```bash
   streamlit run app.py
```

## How to get API keys
- **Gemini API** — [Google AI Studio](https://aistudio.google.com)

## How it works
The agent uses the **ReAct pattern** (Reason + Act):
1. User provides a YouTube URL and a request
2. Agent reads the request and decides which tool to call
3. If summarizing → calls `summarize_video` tool
4. If asking a question → calls `ask_video` tool
5. Result is displayed in the Streamlit UI

## Screenshots
<img width="1610" height="887" alt="Screenshot (1172)" src="https://github.com/user-attachments/assets/fd832781-6f48-4a9d-a11c-785a31e51a5d" />
