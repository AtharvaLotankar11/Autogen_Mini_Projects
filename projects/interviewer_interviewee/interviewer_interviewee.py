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

# === Interviewer Agent ===
interviewer = AssistantAgent(
    name="interviewer",
    model_client=model_client,
    system_message=(
        "You are a professional job interviewer. Conduct a job interview for a software engineer position. "
        "Ask thoughtful, progressively challenging questions about experience, problem-solving, and communication. "
        "Keep your tone professional but engaging."
    )
)

# === Interviewee Agent ===
interviewee = AssistantAgent(
    name="interviewee",
    model_client=model_client,
    system_message=(
        "You are an experienced software engineer applying for a job. "
        "Answer professionally, highlighting your skills, experiences, and thought process. "
        "Feel free to ask clarifying questions if needed. "
        "End the interview politely when it seems complete."
    )
)

async def run_interview():
    """Run the interview simulation"""
    try:
        # Simulate interview with multiple exchanges
        print("Interviewer: Welcome. Let's begin your interview for the software engineer position.")
        
        questions = [
            "Can you tell me about your experience with software development?",
            "How do you approach debugging complex issues?",
            "What's your experience with version control systems like Git?",
            "How do you stay updated with new technologies?",
            "Do you have any questions for us?"
        ]
        
        for i, question in enumerate(questions, 1):
            print(f"\n--- Question {i} ---")
            print(f"Interviewer: {question}")
            
            # Get response from interviewee
            result = await interviewee.run(task=f"Answer this interview question: {question}")
            if result.messages:
                print(f"Interviewee: {result.messages[-1].content}")
            
            if i < len(questions):
                print("Interviewer: Thank you for that answer.")
        
        print("\nInterviewer: Thank you for your time. We'll be in touch soon.")
        print("\n📋 Interview completed successfully!")
        
    except Exception as e:
        print(f"Error during interview simulation: {e}")

# === Start Interview Simulation ===
if __name__ == "__main__":
    if not os.getenv("AUTOGEN_API_KEY"):
        print("Error: AUTOGEN_API_KEY not found in environment variables")
        exit(1)
        
    print("🤖 Simulating Interview Session...\n")
    asyncio.run(run_interview())