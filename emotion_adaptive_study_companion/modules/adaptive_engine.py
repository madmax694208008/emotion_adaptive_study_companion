from modules.questions_db import get_local_question
import random
import os

# Optional: GPT / Gemini API for generating questions
USE_AI_GENERATOR = True
try:
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
except:
    USE_AI_GENERATOR = False

def generate_question(level):
    if not USE_AI_GENERATOR:
        return "Generate your own question!", "Answer"
    prompt = f"Give me one {level} level general knowledge question with answer only, short text."
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    content = resp.choices[0].message.content.strip().split("\n")
    question = content[0]
    answer = content[-1]
    return question, answer

def get_next_question(level, index, asked_count):
    # Every 5 questions generate new AI question
    if asked_count > 0 and asked_count % 5 == 0:
        return generate_question(level)
    else:
        return get_local_question(level)
