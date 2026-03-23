import google.genai as genai
import os
from dotenv import load_dotenv

load_dotenv()

def generate_lesson_plan(topic):
    # The client stays the same
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    
# Change from 2.0-flash to 1.5-flash
    response = client.models.generate_content(
    model="models/gemini-1.5-flash",  # Added 'models/' prefix
    contents=f"Write a short, high-density educational script about {topic}. Under 100 words."
)
    
    return response.text