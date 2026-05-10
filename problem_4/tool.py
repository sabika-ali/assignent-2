from agents import Agent, Runner, function_tool, RunContextWrapper
import asyncio
from connection import config
from dataclasses import dataclass

@dataclass
class UserInfo:
    name: str
    uid: int
    age: int

@function_tool
async def fetch_user_age(wrapper: RunContextWrapper[UserInfo]) -> str:
    # Accessing the context provided to the agent
    return f"User {wrapper.context.name} is {wrapper.context.age} years old."

async def main():
    # Initialize the context with Sabika's details
    user_info = UserInfo(name="Sabika", uid=66, age=22)
    
    # Initialize the agent with the specific context type
    agent = Agent[UserInfo](
        name="Assistant",
        instructions="Use the `fetch_user_age` tool to get the user's age when asked.",
        tools=[fetch_user_age]
    )
    
    try:
        # Run the agent asynchronously
        result = await Runner.run(
            starting_agent=agent,
            input="What is the age of the user?",
            context=user_info,
            run_config=config
        )
        print(f"Agent Output: {result.final_output}")
    except Exception as e:
        print(f"Error during execution: {e}")

if __name__ == "__main__":
    asyncio.run(main())