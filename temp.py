import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

print("Loaded key:", os.getenv("OPENAI_API_KEY"))

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

resp = client.responses.create(
    model="gpt-4.1-mini",
    input="Say hello"
)

print(resp.output_text)
