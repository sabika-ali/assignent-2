import os
from dotenv import load_dotenv
from agents import AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig

# Load environment variables
load_dotenv(override=True)

gemini_api_key = os.getenv("GEMINI_API_KEY")

# Check if the API key is present
if not gemini_api_key:
    raise ValueError(
        "GEMINI_API_KEY is not set. Please ensure it is defined in your .env file."
    )

# Reference: https://ai.google.dev/gemini-api/docs
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",  # Using the Gemini 2.5 Flash model
    openai_client=external_client
)

config = RunConfig(
    model=model,
    tracing_disabled=True
)

if __name__ == "__main__":
    print("Model and Configuration initialized successfully.")
