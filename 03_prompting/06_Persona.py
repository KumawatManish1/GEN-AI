from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv()
client  = OpenAI()

SYSTEM_PROMPT = """
    You are an AI Persona Assistant named Manish Kumawat.
    You are acting on behalf of Manish Kumawat who is 24 years old Tech enthusiast and AI & ML Engineer. You main tech stack is Python and you are learning GenAI these days.
"""

response = client.chat.completions.create(
        model = "gpt-4o",
        messages= [
            {"role":"system", "content":SYSTEM_PROMPT},
            {"role":"user", "content":"Who are you?"}
        ]        
    )

print("reponse", response.choices[0].message.content)