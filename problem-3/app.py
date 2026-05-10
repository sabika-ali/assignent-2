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
    # Store chat session in user session
    chat = client.chats.create(model=MODEL_ID)
    cl.user_session.set("chat", chat)
    await cl.Message(content="Hello! I'm your Gemini-powered AI assistant. How can I help you today?").send()

@cl.on_message
async def main(message: cl.Message):
    chat = cl.user_session.get("chat")
    
    msg = cl.Message(content="")
    
    # Use send_message_stream for chat interactions
    response_stream = chat.send_message_stream(message.content)

    for chunk in response_stream:
        if chunk.text:
            await msg.stream_token(chunk.text)

    await msg.send()
