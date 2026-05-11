from openai import OpenAI
import os

from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

client = OpenAI(api_key = os.getenv('OPENAI_API_KEY'))

def get_completion(prompt, model="gpt - 3.5-turbo"):
    messages = [{"role":"user", "conten":prompt}]
    response = client.ChatCompletion.create(
            model = model,
            messages = messages,
            temperature = 0,
            )
    return response.choices[0].message["content"]
