
import os
from dotenv import load_dotenv
from openai import OpenAI

from prompt import SYSTEM_PROMPT, VERIFY_RESOLUTION_PROMPT


load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY)


def call_openai(message, system_prompt):
    messages = [{"role": "system", "content": system_prompt},
                {"role": "user", "content": message}]
                
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages)
    return response.choices[0].message.content


def model_state_handler(state_flag):
    PROMPT_SET = {
        0 : SYSTEM_PROMPT,
        1 : VERIFY_RESOLUTION_PROMPT
    }

    return PROMPT_SET[state_flag]