from dotenv import load_dotenv
import os
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import anthropic
from src.rag import build_knowledge_base, retrieve
import logger

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def validate_input(text: str):
    """Check if user input is valid."""
    if len(text.strip()) < 3:
        return False, "Please describe your mood or a genre in more detail."
    return True, None

def get_rag_recommendation(user_input: str) -> str:
    """Retrieve context then ask Claude for a recommendation."""
    # Step 1: Retrieve relevant context from knowledge base
    context = retrieve(user_input)

    # Step 2: Build prompt with retrieved context
    prompt = f"""You are a friendly music recommendation assistant.

Here is relevant context about genres and moods to help you answer:
{context}

Based on this context, recommend 3 songs or artists for someone who said:
"{user_input}"

For each recommendation give a 1-2 sentence explanation of why it fits.
Be warm and conversational.
"""

    # Step 3: Send to Claude
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text

if __name__ == "__main__":
    print("Building knowledge base...")
    build_knowledge_base()
    print("\n🎵 RAG-Powered Music Recommender\n")

    while True:
        user_input = input("What are you in the mood for? (or type 'quit'): ")

        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        valid, message = validate_input(user_input)
        if not valid:
            print(f"{message}\n")
            continue

        try:
            result = get_rag_recommendation(user_input)
            logger.log_interaction(user_input, result, success=True)
            print(f"\n{result}\n")
        except Exception as e:
            logger.log_error(str(e))
            print(f"ERROR: {e}\n")