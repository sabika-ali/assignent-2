from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig, Runner
from dotenv import load_dotenv
import os
import sys

# Ensure the terminal can display Urdu characters (UTF-8)
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

# Load environment variables
load_dotenv(override=True)
gemini_api_key = os.getenv("GEMINI_API_KEY")

# Check if the API key is present
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set. Please ensure it is defined in your .env file.")

# Configure the OpenAI-compatible client for Gemini
# Reference: https://ai.google.dev/gemini-api/docs
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Initialize the model
model = OpenAIChatCompletionsModel(
    model="gemini-flash-latest",
    openai_client=external_client
)

# Set up the run configuration
config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

# Create the Translator Agent
agent = Agent(
    name="Translator",
    instructions="You are a helpful translator. Translate English sentences into Urdu. Provide the translation in Roman Urdu in parentheses (ending with a period) followed by the Urdu script."
)

# Run the agent synchronously
print("--- Translation Agent ---")
response = Runner.run_sync(
    agent,
    input="My name is Sabika",
    run_config=config
)

# Print the final result
print(response)
