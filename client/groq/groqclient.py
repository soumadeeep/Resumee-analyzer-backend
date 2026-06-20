import os
from dotenv import load_dotenv
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

from groq import Groq

client = Groq(
    api_key=groq_api_key
)