from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENAI_API_KEY"),
)

async def get_chat_response(message: str) -> str:
    completion = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[{"role": "user", "content": message}],
        extra_headers={
             # "HTTP-Referer": "<YOUR_SITE_URL>",  # Optional: for rankings on openrouter.ai
             # "X-Title": "<YOUR_SITE_NAME>",      # Optional: for rankings on openrouter.ai
        },
        extra_body={},
    )
    return completion.choices[0].message.content
