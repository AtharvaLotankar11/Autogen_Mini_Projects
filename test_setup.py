#!/usr/bin/env python3
"""
Test script to verify setup
"""
import os
import sys
from dotenv import load_dotenv

def test_imports():
    """Test if all required packages can be imported"""
    print("🧪 Testing imports...")
    
    try:
        from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
        print("✅ autogen imported successfully")
    except ImportError:
        print("❌ autogen import failed")
        return False
    
    try:
        import groq
        print("✅ groq imported successfully")
    except ImportError:
        print("❌ groq import failed")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✅ python-dotenv imported successfully")
    except ImportError:
        print("❌ python-dotenv import failed")
        return False
    
    return True

def test_env():
    """Test environment variables"""
    print("\n🔑 Testing environment...")
    
    load_dotenv()
    
    if os.getenv("AUTOGEN_API_KEY"):
        print("✅ AUTOGEN_API_KEY found")
        return True
    else:
        print("❌ AUTOGEN_API_KEY not found in .env")
        return False

def test_file_structure():
    """Test if all project files exist"""
    print("\n📁 Testing file structure...")
    
    required_files = [
        "projects/cot_react/cot_react.py",
        "projects/human_chat/human_chat.py",
        "projects/interview_bot/interview_bot.py",
        "projects/comedy_bot/comedy_bot.py",
        "projects/web_bot/web_bot.py",
        "run_project.py",
        "requirements.txt",
        ".env"
    ]
    
    all_exist = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} missing")
            all_exist = False
    
    return all_exist

def main():
    """Main test function"""
    print("🔍 Testing Autogen Projects Setup")
    print("=" * 40)
    
    tests = [
        ("Imports", test_imports),
        ("Environment", test_env),
        ("File Structure", test_file_structure)
    ]
    
    all_passed = True
    for test_name, test_func in tests:
        if not test_func():
            all_passed = False
    
    print("\n" + "=" * 40)
    if all_passed:
        print("🎉 All tests passed! Setup is complete.")
        print("Run 'python run_project.py' to start using the projects")
    else:
        print("❌ Some tests failed. Please check the setup.")
        sys.exit(1)

if __name__ == "__main__":
    main()