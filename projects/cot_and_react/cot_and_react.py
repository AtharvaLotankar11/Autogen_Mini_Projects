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

# === Assistant Agent using CoT + ReAct ===
reasoning_bot = AssistantAgent(
    name="Reasoning_Bot",
    model_client=model_client,
    system_message=(
        "You are a highly intelligent assistant. "
        "For any problem, reason step-by-step before giving a final answer (Chain of Thought). "
        "If solving a complex task, describe actions or suggest tool usage (ReAct)."
    )
)

# Note: UserProxyAgent not needed for direct async calls

# === Start Chat Loop ===
async def start_cot_react_chat():
    print("Welcome to the CoT + ReAct Assistant!")
    print("Type your question or type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in {"exit", "quit"}:
            print("Session ended.")
            break

        try:
            # Assistant will think step-by-step and possibly use actions
            result = await reasoning_bot.run(task=user_input)
            if result.messages:
                print(f"\nReasoning Bot: {result.messages[-1].content}\n")
        except Exception as e:
            print(f"Error: {e}")

# === Run ===
if __name__ == "__main__":
    if not os.getenv("AUTOGEN_API_KEY"):
        print("Error: AUTOGEN_API_KEY not found in environment variables")
        exit(1)
    asyncio.run(start_cot_react_chat())