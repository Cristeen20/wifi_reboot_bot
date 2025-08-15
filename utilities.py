import json

from llm_client import call_openai
from prompt import REBOOT_SYSTEM_PROMPT, CONCLUSION_PROMPT


def message_history_handle(messages, agent, message):
    messages.append({"role": agent, "content": message})
    return messages


def handle_technical_issue(response):
    arguments = json.loads(response.choices[0].message.function_call.arguments)
    reboot_flag = arguments['reboot_flag']
    if reboot_flag:
        response_return = call_openai("give steps to initiate a router reboot",REBOOT_SYSTEM_PROMPT)
    else:
        response_return = call_openai("Apologise mentioning its unable to suggest a solution at the moment and stop the conversation",CONCLUSION_PROMPT) 
    return response_return


