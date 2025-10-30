#!/usr/bin/env python3
"""
Setup script for Autogen projects
"""
import os
import subprocess
import sys

def install_requirements():
    """Install required packages"""
    print("📦 Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def check_env_file():
    """Check if .env file exists"""
    if os.path.exists(".env"):
        print("✅ .env file found")
        return True
    else:
        print("⚠️ .env file not found")
        print("Please create a .env file with your GROQ_API_KEY")
        return False

def create_directories():
    """Create necessary directories"""
    dirs = [
        "projects/web_bot/generated_sites"
    ]
    
    for dir_path in dirs:
        os.makedirs(dir_path, exist_ok=True)
        print(f"📁 Created directory: {dir_path}")

def main():
    """Main setup function"""
    print("🚀 Setting up Autogen Projects...")
    print("=" * 40)
    
    # Create directories
    create_directories()
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Check environment
    check_env_file()
    
    print("\n✅ Setup complete!")
    print("Run 'python run_project.py' to start using the projects")

if __name__ == "__main__":
    main()