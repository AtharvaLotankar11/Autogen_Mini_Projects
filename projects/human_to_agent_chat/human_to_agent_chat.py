import os
import sys
import asyncio
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from utils.groq_client import GroqChatCompletionClient

# Load environment variables
load_dotenv()

# Create model client
model_client = GroqChatCompletionClient(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("AUTOGEN_API_KEY")
)

# Create an AI Assistant Agent
assistant = AssistantAgent(
    name="groq_assistant",
    model_client=model_client,
    system_message="You are a helpful AI Assistant."
)

# Note: UserProxyAgent not needed for direct async calls

# Function to handle interaction loop
async def chat_with_assistant():
    print("Start chatting with the AI Assistant! Type 'exit' or 'quit' to end.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Ending the conversation!")
            break
        
        try:
            result = await assistant.run(task=user_input)
            if result.messages:
                print(f"Assistant: {result.messages[-1].content}")
        except Exception as e:
            print(f"Error: {e}")

# Start the chat loop
if __name__ == "__main__":
    if not os.getenv("AUTOGEN_API_KEY"):
        print("Error: AUTOGEN_API_KEY not found in environment variables")
        exit(1)
    asyncio.run(chat_with_assistant())