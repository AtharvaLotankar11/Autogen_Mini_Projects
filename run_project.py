#!/usr/bin/env python3
"""
Main runner script for Autogen projects
"""
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def check_requirements():
    """Check if required packages are installed"""
    try:
        from autogen_agentchat.agents import AssistantAgent
        import groq
        print("✅ Required packages found")
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_api_key():
    """Check if API key is set"""
    if not os.getenv("AUTOGEN_API_KEY"):
        print("❌ AUTOGEN_API_KEY not found in .env file")
        return False
    print("✅ API key found")
    return True

def show_menu():
    """Display project menu"""
    print("\n🤖 Autogen Projects Menu")
    print("=" * 30)
    print("1. Chain of Thought (CoT) and ReAct")
    print("2. Human To Agent Chat")
    print("3. Interviewer - Interviewee")
    print("4. Stand-Up Comedy Multiagent")
    print("5. Bootstrap Agent")
    print("0. Exit")
    print("=" * 30)

def run_project(choice):
    """Run selected project"""
    projects = {
        "1": ("projects/cot_and_react/cot_and_react.py", "Chain of Thought (CoT) and ReAct"),
        "2": ("projects/human_to_agent_chat/human_to_agent_chat.py", "Human To Agent Chat"),
        "3": ("projects/interviewer_interviewee/interviewer_interviewee.py", "Interviewer - Interviewee"),
        "4": ("projects/standup_comedy_multiagent/standup_comedy_multiagent.py", "Stand-Up Comedy Multiagent"),
        "5": ("projects/bootstrap_agent/bootstrap_agent.py", "Bootstrap Agent")
    }
    
    if choice in projects:
        script_path, name = projects[choice]
        print(f"\n🚀 Starting {name}...")
        print("-" * 40)
        
        try:
            # Change to project directory and run
            os.system(f"python {script_path}")
        except KeyboardInterrupt:
            print(f"\n⏹️ {name} stopped by user")
        except Exception as e:
            print(f"❌ Error running {name}: {e}")
    else:
        print("❌ Invalid choice")

def main():
    """Main function"""
    print("🔍 Checking requirements...")
    
    if not check_requirements() or not check_api_key():
        sys.exit(1)
    
    while True:
        show_menu()
        choice = input("\nEnter your choice (0-5): ").strip()
        
        if choice == "0":
            print("👋 Goodbye!")
            break
        
        run_project(choice)
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()