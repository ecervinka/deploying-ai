import gradio as gr
#from assignment_chat.main import assignment_chat
from dotenv import load_dotenv
from typing import Optional
import os
from openai import OpenAI


from prompts import SYSTEM_PROMPT
from weather_service import get_weather
from functions import calculate_pace
from guardrails import check_guardrails

##from utils.logger import get_logger
##_logs = get_logger(__name__)

load_dotenv('../.secrets')
print("KEY FOUND:", os.getenv("API_GATEWAY_KEY") is not None)

oepn_ai_model = "gpt-4o-mini"
if not os.environ.get("API_GATEWAY_KEY"):
    raise ValueError("Missing API_GATEWAY_KEY environment variable")

#adding client
client = OpenAI(
    base_url="https://k7uffyg03f.execute-api.us-east-1.amazonaws.com/prod/openai/v1",
    api_key="anything",
    default_headers={
        "x-api-key": os.getenv("API_GATEWAY_KEY")
    }
)

#creating the pacepal agent

## testing
#def chat(message, history):
#    return f"I am PacePal! You said: {message}"



def chat(message, history):

    #guardrails
    guardrail_response = check_guardrails(message)
    if guardrail_response:
        return guardrail_response

    #weather function
    if "weather" in message.lower() or "outside" in message.lower() or "run today" in message.lower():

        weather = get_weather(
            43.6532,
            -79.3832
        )
        return f"""
                Current running conditions:
                Temperature: {weather['temperature_2m']}°C
                Rain: {weather['precipitation']} mm
                Wind speed: {weather['wind_speed_10m']} km/h
                """ 
    
    #pace function
    if "pace" in message.lower() and "km" in message.lower():

        return calculate_pace(10,55)

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    messages.extend(history)

    messages.append({
        "role": "user",
        "content": message
    })

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    return response.choices[0].message.content


#gradio set up
demo = gr.ChatInterface(
    fn=chat,
    type="messages",
    title="🏃 PacePal Running Assistant",
    description="Your AI running coach for weather, training, and pacing advice."
)


if __name__ == "__main__":
    print("Starting PacePal Chat App...")
    demo.launch()

