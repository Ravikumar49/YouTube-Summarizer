from youtube_transcript_api import YouTubeTranscriptApi
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")  # free and fast

def get_transcript(url):
    video_id = url.split("v=")[-1]
    ytt = YouTubeTranscriptApi()
    fetched = ytt.fetch(video_id)
    full_text = " ".join([chunk.text for chunk in fetched])
    return full_text

def summarize(transcript):
    response = model.generate_content(
        f"Summarize this YouTube transcript in 5 bullet points:\n\n{transcript[:4000]}"
    )
    return response.text

def answer_question(url, question):
    transcript = get_transcript(url)
    response = model.generate_content(
        f"Based on this YouTube transcript, answer the following question:\n\nTranscript: {transcript[:4000]}\n\nQuestion: {question}"
    )
    return response.text

if __name__ == "__main__":
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    print("Fetching transcript...")
    transcript = get_transcript(url)
    print("Summarizing...")
    summary = summarize(transcript)
    print(summary)