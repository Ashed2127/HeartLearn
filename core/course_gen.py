import ollama
import re

def generate_lesson_plan(topic):
    """
    Generates a high-density educational script using local DeepSeek-R1.
    Optimized for 8GB RAM systems.
    """
    try:
        # 1. Call the local Ollama model
        response = ollama.chat(
            model='deepseek-r1:1.5b',
            messages=[
                {
                    'role': 'user',
                    'content': f"Write a short, high-density educational script about {topic}. Under 100 words. Style: Fireship YouTube channel. Use emojis and fast-paced language."
                }
            ]
        )
        
        full_content = response['message']['content']

        # 2. Clean the output
        # DeepSeek-R1 outputs its 'thoughts' inside <think> tags. 
        # We strip those out so the Telegram user only sees the script.
        clean_script = re.sub(r'<think>.*?</think>', '', full_content, flags=re.DOTALL).strip()
        
        return clean_script

    except Exception as e:
        return f"⚠️ Local AI Error: {str(e)}\nMake sure Ollama is running!"