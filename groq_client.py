import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Fetch API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Friendly check
if not GROQ_API_KEY:
    raise ValueError(
        "⚠️ GROQ_API_KEY is not set!\n"
        "1. Create a .env file in the project root.\n"
        "2. Add the line: GROQ_API_KEY=your_actual_groq_api_key_here\n"
        "3. Make sure python-dotenv is installed and .env is UTF-8 encoded.\n"
        "4. Restart your script."
    )

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

def ask_groq(messages: list, model: str = "llama-3.3-70b-versatile") -> str:
    """
    Send messages to Groq LLaMA and get a response.
    Returns a string with the model's reply.
    """
    try:
        response = client.chat.completions.create(messages=messages, model=model)
        return response.choices[0].message.content
    except Exception as e:
        return f"⚠️ Error calling Groq API: {e}"
