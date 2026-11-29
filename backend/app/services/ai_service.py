
import os
import time

from google import genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None


def improve_complaint(description: str):
    """
    Improve a citizen's complaint description using Gemini AI.
    """

    if client is None:
        raise ValueError("Gemini API key is not configured.")

    prompt = f"""
Improve this civic complaint.

- Correct grammar and spelling.
- Make it clear and professional.
- Preserve the original meaning.
- Do not add facts.
- Return only the improved complaint.

Complaint:
{description}
"""

    start_time = time.perf_counter()

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    elapsed_time = time.perf_counter() - start_time
    print(f"Gemini response time: {elapsed_time:.2f} seconds")

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text.strip()
