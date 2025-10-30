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

# Define Agent: Cathy the Comedian
cathy = AssistantAgent(
    name="cathy",
    model_client=model_client,
    system_message="Your name is Cathy and you are a stand-up comedian."
)

# Define Agent: Joe the Comedian
joe = AssistantAgent(
    name="joe",
    model_client=model_client,
    system_message=(
        "Your name is Joe and you are a stand-up comedian. "
        "Start the next joke from the punchline of the previous joke."
    )
)

async def run_comedy_battle():
    """Run the comedy battle"""
    try:
        # Simulate comedy battle
        print("🎭 Comedy Battle Starting!\n")
        
        # Joe starts
        joe_result = await joe.run(task="Tell a funny joke to start our comedy battle!")
        if joe_result.messages:
            print(f"Joe: {joe_result.messages[-1].content}")
        
        # Cathy responds
        cathy_result = await cathy.run(task="Respond with an even funnier joke!")
        if cathy_result.messages:
            print(f"\nCathy: {cathy_result.messages[-1].content}")
        
        # Joe's comeback
        joe_result2 = await joe.run(task="Make a comeback joke that's even better!")
        if joe_result2.messages:
            print(f"\nJoe: {joe_result2.messages[-1].content}")
        
        # Cathy's final joke
        cathy_result2 = await cathy.run(task="End with your best joke to win this battle!")
        if cathy_result2.messages:
            print(f"\nCathy: {cathy_result2.messages[-1].content}")
        
        print("\n🎭 Comedy session completed!")
    except Exception as e:
        print(f"Error during comedy session: {e}")

# Initiate chat between Joe and Cathy
if __name__ == "__main__":
    if not os.getenv("AUTOGEN_API_KEY"):
        print("Error: AUTOGEN_API_KEY not found in environment variables")
        exit(1)
        
    print("Starting stand-up comedy battle between Joe and Cathy...\n")
    asyncio.run(run_comedy_battle())