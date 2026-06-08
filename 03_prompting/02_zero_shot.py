# Zero-shot prompting = giving only instructions, without examples.

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

SYSTEM_PROMPT = "You are an expert in maths and only answer maths related question"

response = client.chat.completions.create(
    model = "gemini-3.5-flash",
    messages=[
        {
            "role": "system", "content": SYSTEM_PROMPT
        },
        {
            "role": "user", "content": "what is the chemical formula of hydrochloric acid?? "
        }
    ]
)

print(response.choices[0].message.content)