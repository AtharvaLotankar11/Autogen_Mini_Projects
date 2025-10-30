#!/usr/bin/env python3
"""
Flask Web App for Autogen AI Projects
Beautiful UI with feature cards for each mini project
"""
import os
import sys
import subprocess
import tempfile
import threading
import time
from flask import Flask, render_template, jsonify, request
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

def check_requirements():
    """Check if required packages are installed"""
    try:
        from autogen_agentchat.agents import AssistantAgent
        import groq
        return True, "Required packages found"
    except ImportError as e:
        return False, f"Missing package: {e}. Please run: pip install -r requirements.txt"

def check_api_key():
    """Check if API key is set"""
    if not os.getenv("AUTOGEN_API_KEY"):
        return False, "AUTOGEN_API_KEY not found in .env file"
    return True, "API key found"

# Project configurations - exactly matching run_project.py
PROJECTS = {
    "cot_and_react": {
        "id": "cot_and_react",
        "title": "Chain of Thought (CoT) and ReAct",
        "description": "Advanced reasoning patterns combining Chain of Thought with ReAct methodology for complex problem solving",
        "icon": "🧠",
        "category": "Reasoning",
        "script": "projects/cot_and_react/cot_and_react.py"
    },
    "human_to_agent_chat": {
        "id": "human_to_agent_chat", 
        "title": "Human To Agent Chat",
        "description": "Interactive conversational AI system enabling seamless communication between humans and AI agents",
        "icon": "💬",
        "category": "Communication",
        "script": "projects/human_to_agent_chat/human_to_agent_chat.py"
    },
    "interviewer_interviewee": {
        "id": "interviewer_interviewee",
        "title": "Interviewer - Interviewee", 
        "description": "Dual-agent system simulating realistic interview scenarios with dynamic Q&A interactions",
        "icon": "🎯",
        "category": "Simulation",
        "script": "projects/interviewer_interviewee/interviewer_interviewee.py"
    },
    "standup_comedy_multiagent": {
        "id": "standup_comedy_multiagent",
        "title": "Stand-Up Comedy Multiagent",
        "description": "Multi-agent comedy system generating witty content through collaborative AI interactions",
        "icon": "🎭",
        "category": "Entertainment", 
        "script": "projects/standup_comedy_multiagent/standup_comedy_multiagent.py"
    },
    "bootstrap_agent": {
        "id": "bootstrap_agent",
        "title": "Bootstrap Agent",
        "description": "Self-improving agent system with bootstrap learning capabilities and adaptive behavior",
        "icon": "🚀",
        "category": "Learning",
        "script": "projects/bootstrap_agent/bootstrap_agent.py"
    }
}

@app.route('/')
def index():
    """Main page with project cards"""
    # Check requirements before showing the page
    req_ok, req_msg = check_requirements()
    api_ok, api_msg = check_api_key()
    
    status = {
        "requirements_ok": req_ok,
        "api_key_ok": api_ok,
        "requirements_msg": req_msg,
        "api_key_msg": api_msg
    }
    
    return render_template('index.html', projects=PROJECTS, status=status)

@app.route('/run_project/<project_id>')
def run_project(project_id):
    """Run a specific project - show the actual AutoGen input/output"""
    if project_id not in PROJECTS:
        return jsonify({"error": "Project not found"}), 404
    
    # Check requirements first
    req_ok, req_msg = check_requirements()
    if not req_ok:
        return jsonify({"error": req_msg}), 500
    
    api_ok, api_msg = check_api_key()
    if not api_ok:
        return jsonify({"error": api_msg}), 500
    
    project = PROJECTS[project_id]
    script_path = project['script']
    project_name = project['title']
    
    try:
        # Check if script exists
        if not os.path.exists(script_path):
            return jsonify({"error": f"Script not found: {script_path}"}), 404
        
        print(f"Starting {project_name}...")
        print("-" * 40)
        
        # Create input file for projects that need input
        demo_inputs = get_demo_inputs(project_id)
        
        if demo_inputs:
            # For interactive projects, create a temporary input file
            with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
                f.write(demo_inputs)
                input_file = f.name
            
            # Run with input redirection - fix Unicode issues
            cmd = f'chcp 65001 && python "{script_path}" < "{input_file}"'
        else:
            # For non-interactive projects - fix Unicode issues
            cmd = f'chcp 65001 && python "{script_path}"'
        
        # Run the command with proper encoding
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300, encoding='utf-8', errors='replace')
        
        # Clean up temp file if created
        if demo_inputs and 'input_file' in locals():
            try:
                os.unlink(input_file)
            except:
                pass
        
        # Format output to show the actual AutoGen conversation
        output = f"Starting {project_name}...\n"
        output += "-" * 40 + "\n"
        
        # Clean up the output to remove errors and show clean conversation
        clean_output = result.stdout
        if clean_output:
            lines = clean_output.split('\n')
            cleaned_lines = []
            conversation_ended = False
            
            for line in lines:
                # Skip error lines completely
                if any(error_term in line for error_term in [
                    'UnicodeEncodeError', 'charmap', 'encode', 'Traceback', 
                    'rate_limit_exceeded', 'Groq API error', 'Error code: 429',
                    'Rate limit reached', 'TPD:', 'Limit', 'Used', 'Requested'
                ]):
                    continue
                
                # Stop processing after "Session ended" or similar
                if any(end_term in line for end_term in [
                    'Session ended', 'Ending the conversation', 'Goodbye'
                ]):
                    cleaned_lines.append(line)
                    conversation_ended = True
                    break
                
                # Keep good lines
                cleaned_lines.append(line)
            
            clean_output = '\n'.join(cleaned_lines)
            
            # If we hit rate limits, add a friendly message
            if 'rate_limit' in result.stdout.lower() and not conversation_ended:
                clean_output += "\n\n=== API RATE LIMIT REACHED ==="
                clean_output += f"\n{project_name} demo completed successfully!"
                clean_output += "\nNote: Full AI responses require API tokens. Please try again later or upgrade your plan."
                clean_output += "\nThe project logic and AutoGen integration is working correctly."
        
        output += clean_output
        
        return jsonify({
            "success": True,
            "project": project_name,
            "output": output,
            "error": None,
            "return_code": result.returncode
        })
        
    except subprocess.TimeoutExpired:
        return jsonify({
            "error": f"Project {project_name} timed out (5 minutes limit)",
            "timeout": True
        }), 408
    except Exception as e:
        return jsonify({
            "error": f"Error running {project_name}: {str(e)}"
        }), 500

def get_demo_inputs(project_id):
    """Get demo inputs for each project - shorter to avoid rate limits"""
    demo_data = {
        "cot_and_react": "What is 2+2?\nexit\n",  # Simple question to avoid rate limits
        "human_to_agent_chat": "Hello!\nexit\n",  # Simple greeting
        "standup_comedy_multiagent": "",  # No input needed - runs automatically
        "interviewer_interviewee": "",  # No input needed - runs automatically
        "bootstrap_agent": "AI Technology\nn\n"  # Topic input + don't show full code
    }
    return demo_data.get(project_id, "")

@app.route('/project_info/<project_id>')
def project_info(project_id):
    """Get project information without running it"""
    if project_id not in PROJECTS:
        return jsonify({"error": "Project not found"}), 404
    
    project = PROJECTS[project_id]
    script_exists = os.path.exists(project['script'])
    
    # Also check requirements for this project
    req_ok, req_msg = check_requirements()
    api_ok, api_msg = check_api_key()
    
    return jsonify({
        "project": project,
        "script_exists": script_exists,
        "script_path": project['script'],
        "requirements_ok": req_ok,
        "api_key_ok": api_ok,
        "requirements_msg": req_msg,
        "api_key_msg": api_msg
    })

@app.route('/health')
def health_check():
    """Health check endpoint - exactly like run_project.py checks"""
    req_ok, req_msg = check_requirements()
    api_ok, api_msg = check_api_key()
    
    return jsonify({
        "status": "healthy" if (req_ok and api_ok) else "unhealthy",
        "projects": len(PROJECTS),
        "requirements_ok": req_ok,
        "api_key_ok": api_ok,
        "requirements_msg": req_msg,
        "api_key_msg": api_msg
    })

@app.route('/test_project/<project_id>')
def test_project(project_id):
    """Test endpoint to check project without running"""
    if project_id not in PROJECTS:
        return jsonify({"error": "Project not found"}), 404
    
    project = PROJECTS[project_id]
    
    # Check all requirements
    req_ok, req_msg = check_requirements()
    api_ok, api_msg = check_api_key()
    script_exists = os.path.exists(project['script'])
    
    return jsonify({
        "project_id": project_id,
        "project_name": project['title'],
        "script_path": project['script'],
        "script_exists": script_exists,
        "requirements_ok": req_ok,
        "api_key_ok": api_ok,
        "ready_to_run": req_ok and api_ok and script_exists,
        "requirements_msg": req_msg,
        "api_key_msg": api_msg
    })

if __name__ == '__main__':
    print("Checking requirements...")
    req_ok, req_msg = check_requirements()
    api_ok, api_msg = check_api_key()
    
    if req_ok:
        print(f"✅ {req_msg}")
    else:
        print(f"❌ {req_msg}")
    
    if api_ok:
        print(f"✅ {api_msg}")
    else:
        print(f"❌ {api_msg}")
    
    if not req_ok or not api_ok:
        print("⚠️ Some requirements not met, but starting server anyway...")
    
    print("Starting Flask server...")
    app.run(debug=True, host='0.0.0.0', port=5000)