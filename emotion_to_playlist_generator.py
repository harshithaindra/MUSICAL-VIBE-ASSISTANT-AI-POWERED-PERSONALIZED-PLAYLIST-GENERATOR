# emotion_to_playlist_generator.py

from rag_helper import get_relevant_songs
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
model = "gemini-2.5-flash"
def generate_playlist(query: str):
    """
    Generate a playlist using both RAG (vector DB) and Gemini LLM.
    """
    # Step 1: Try retrieving from RAG
    rag_results = get_relevant_songs(query, k=3)

    # Step 2: Summarize with Gemini LLM
    llm = ChatGoogleGenerativeAI(model=model, api_key=api_key)

    if rag_results:
        rag_text = "\n".join(rag_results)
        final_prompt = f"""
        The user feels: "{query}".

        From my database, here are some matching songs:
        {rag_text}

        Please present these songs in a nice, well-formatted playlist
        and suggest 2–3 more songs if possible.
        """
    else:
        final_prompt = f"""
        The user feels: "{query}".

        I could not find exact matches in my database.
        Please generate a good playlist based on this mood.
        """

    response = llm.invoke(final_prompt)
    return response.content


# ✅ Function Gradio will use
def ai_chatbot(message, history=[]):
    """
    Wrapper for Gradio chat interface.
    Takes user message and returns AI-generated playlist.
    """
    return generate_playlist(message)


# ✅ Run directly from terminal (for quick testing)
if __name__ == "__main__":
    user_query = input("Enter your current mood or feeling: ")
    print("\n🎵 Your Personalized Playlist 🎵\n")
    print(generate_playlist(user_query))
