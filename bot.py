

import json
import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

from utilities import handle_technical_issue
from prompt import identified_technical_issue
from llm_client import model_state_handler



load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY)


def call_openai_function(messages:list):
    functions = {
        "identified_technical_issue": handle_technical_issue
    }
    
    SYSTEM_PROMPT = model_state_handler(st.session_state.state_flag)
     
     
    system_message = [{"role": "system", "content": SYSTEM_PROMPT}]
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages= system_message + messages,
        functions=[identified_technical_issue])
    print(response.choices[0])
    
    if 'function_call' in response.choices[0].finish_reason:
        function_name = response.choices[0].message.function_call.name
        
        st.session_state.state_flag = min(st.session_state.state_flag + 1,1)

        return functions[function_name](response)
    else:
        return response.choices[0].message.content
    


# Streamlit UI
st.title("Wifi Connectivity Support Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "state_flag" not in st.session_state:
    st.session_state.state_flag = 0

# Display chat history
chat_history_container = st.empty()
with chat_history_container.container():
    # Limit the number of messages displayed to the last 4
    for message in st.session_state.messages[-4:]:
        if message["role"] == "user":
            st.markdown(f"<div style='text-align: right; background-color: #dcf8c6; padding: 10px; border-radius: 10px; margin: 10px;'>{message['content']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='text-align: left; background-color: #f1f0f0; padding: 10px; border-radius: 10px; margin: 10px;'>{message['content']}</div>", unsafe_allow_html=True)

# Input box at the bottom
with st.form(key='user_input_form', clear_on_submit=True):
    
    user_input = st.text_input("Type your message here...")
    submit_button = st.form_submit_button(label='Send')
    

    if submit_button and user_input:
        # Append user message to chat history
        st.session_state.messages.append({"role": "user", "content": user_input})
        # Get response from OpenAI
        
        response = call_openai_function(st.session_state.messages)
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()
        


