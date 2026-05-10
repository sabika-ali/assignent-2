import os
import chainlit as cl
from google import genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini Client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_ID = "gemini-2.5-flash-lite"

@cl.on_chat_start
async def start():
    await cl.Message(content="Hello! I'm your Gemini-powered AI assistant. How can I help you today?").send()

@cl.on_message
async def main(message: cl.Message):
    msg = cl.Message(content="")
    
    # Use generate_content_stream for stateless interactions
    response_stream = client.models.generate_content_stream(
        model=MODEL_ID,
        contents=message.content
    )

    for chunk in response_stream:
        if chunk.text:
            await msg.stream_token(chunk.text)

    await msg.send()

