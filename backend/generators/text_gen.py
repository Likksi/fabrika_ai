import openai
import os
from dotenv import load_dotenv

load_dotenv()

openai.base_url = "https://api.deepseek.com/v1/"
openai.api_key = os.getenv("OPENAI_API_KEY")

async def generate_text(prompt: str, content_type: str, tone: str, language: str) -> str:
    system_prompt = f"You are a professional copywriter. Write {content_type} in {language} with {tone} tone. Topic: {prompt}"

    response = openai.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        temperature=0.8,
        max_tokens=2000
    )

    return response.choices[0].message.content