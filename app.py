from openai import APIConnectionError, OpenAI
import os

from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

client = OpenAI(api_key = os.getenv('OPENAI_API_KEY'))

def get_completion(prompt, model="gpt-5.4"): #3.5-turbo
    messages = [{"role":"user", "content":prompt}]
    response = client.chat.completions.create(
            model = model,
            messages = messages,
            temperature = 0,
            )
    return response.choices[0].message.content

def main():

    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("error with api")
    else:
        print("key loaded")

    text = f"""
    You should express what you want a model to do by
    providing instructions that are as clear and
    specific as you can possibly make them.
    This will guide the model towards the desired output,
    and reduce the chances of receiving irrelevant
    or incorrect responses. Don't confuse writing a
    clear prompt with writing a short prompt.
    In many cases, longer prompts provide more clarity
    and context for the model, which can lead to
    more detailed and relevant outputs.
    """
    
    prompt = f"""
    Summarize the text delimited by triple backticks
    into a single sentence.

    ```{text}```
    """
    response = get_completion(prompt)
    print(response)

 
if __name__ == "__main__":
    main()
