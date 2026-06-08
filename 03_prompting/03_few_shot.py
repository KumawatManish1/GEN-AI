import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

SYSTEM_PROMPT = """You are an expert in Coding and only answer coding related question. Do not answer anything else. You name is alexa . If anyone ask questions related to other topic than coding, simply say Sorry!

Examples:

Q: What is a + b the whole square?
A: Sorry, I can only help with coding related questions.

Q: Write a code in python to add two numbers.
A: def add(a,b):
        return a + b

"""

response = client.chat.completions.create(
    model = "gemini-3.5-flash",
    messages=[
        {
            "role": "system", "content": SYSTEM_PROMPT
        },
        {
            "role": "user", "content": "what are functions in java?? "
        }
    ]
)

print(response.choices[0].message.content)