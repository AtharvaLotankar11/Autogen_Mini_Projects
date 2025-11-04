<div align="center">

# 🤖 Agentic AI Projects

### *Autonomous Multi-Agent Systems Powered by AutoGen & Groq*

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![AutoGen](https://img.shields.io/badge/AutoGen-Latest-00ADD8?style=for-the-badge&logo=microsoft&logoColor=white)](https://microsoft.github.io/autogen/)
[![Groq](https://img.shields.io/badge/Groq-LLM-FF6B6B?style=for-the-badge&logo=ai&logoColor=white)](https://groq.com/)
[![Flask](https://img.shields.io/badge/Flask-Web_UI-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

<img src="https://raw.githubusercontent.com/microsoft/autogen/main/website/static/img/ag.svg" width="120" alt="AutoGen Logo">

*Experience the future of AI collaboration through intelligent multi-agent systems*

[🚀 Quick Start](#-quick-start) • [📦 Projects](#-projects) • [🎨 Web UI](#-web-interface) • [📖 Documentation](#-documentation)

</div>

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🎯 **Multi-Agent Architecture**
- Collaborative AI agents working together
- Advanced reasoning patterns (CoT & ReAct)
- Dynamic conversation flows
- Self-improving systems

</td>
<td width="50%">

### 🚀 **Modern Tech Stack**
- Microsoft AutoGen framework
- Groq LLM integration (llama-3.3-70b)
- Beautiful Flask web interface
- Async/await architecture

</td>
</tr>
</table>

---

## 📦 Projects

<div align="center">

| Icon | Project | Description | Category |
|:----:|---------|-------------|----------|
| 🧠 | **Chain of Thought & ReAct** | Advanced reasoning combining CoT with ReAct methodology for complex problem-solving | *Reasoning* |
| 💬 | **Human-Agent Chat** | Interactive conversational AI enabling seamless human-AI communication | *Communication* |
| 🎯 | **Interview Simulation** | Dual-agent system simulating realistic job interviews with dynamic Q&A | *Simulation* |
| 🎭 | **Stand-Up Comedy** | Multi-agent comedy system generating witty content through AI collaboration | *Entertainment* |
| 🚀 | **Bootstrap Agent** | Self-improving agent with bootstrap learning and adaptive behavior | *Learning* |

</div>

---

## 🎨 Web Interface

<div align="center">

### *Beautiful, Modern, Responsive*

```
🌐 Launch the web UI and interact with all projects through an elegant interface
```

**Features:**
- 🎨 Teal-to-Lilac gradient theme
- 🌓 Light/Dark mode toggle
- 📱 Fully responsive design
- ⚡ Real-time project execution
- 🎯 Interactive project cards

</div>

---

## 🚀 Quick Start

### Prerequisites

```bash
# Python 3.8 or higher
python --version
```

### Installation

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd agentic-ai-projects

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up environment variables
# Create a .env file with:
AUTOGEN_API_KEY=your_groq_api_key_here
```

### Running Projects

<table>
<tr>
<td width="50%">

#### 🌐 **Web Interface** (Recommended)
```bash
python app.py
```
Then open: `http://localhost:5000`

</td>
<td width="50%">

#### 🖥️ **Command Line**
```bash
# Interactive menu
python run_project.py

# Or run directly
python projects/cot_and_react/cot_and_react.py
```

</td>
</tr>
</table>

---

## 📖 Documentation

### Project Structure

```
📁 agentic-ai-projects/
├── 🌐 app.py                    # Flask web application
├── 🎮 run_project.py            # CLI project launcher
├── 📋 requirements.txt          # Python dependencies
├── 🔐 .env                      # Environment variables
├── 📁 projects/
│   ├── 🧠 cot_and_react/
│   ├── 💬 human_to_agent_chat/
│   ├── 🎯 interviewer_interviewee/
│   ├── 🎭 standup_comedy_multiagent/
│   └── 🚀 bootstrap_agent/
├── 📁 templates/
│   └── index.html               # Web UI template
├── 📁 static/
│   ├── css/                     # Stylesheets
│   └── js/                      # JavaScript
└── 📁 utils/
    └── groq_client.py           # Groq API client
```

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `AUTOGEN_API_KEY` | Your Groq API key | ✅ Yes |

### API Keys

Get your free Groq API key:
1. Visit [console.groq.com](https://console.groq.com/)
2. Sign up for a free account
3. Generate an API key
4. Add it to your `.env` file

---

## 🛠️ Technical Details

### Dependencies

```python
pyautogen              # Microsoft AutoGen framework
autogen-ext[groq]      # Groq extension for AutoGen
python-dotenv          # Environment variable management
groq                   # Groq API client
flask                  # Web framework
```

### Architecture

```mermaid
graph LR
    A[User] --> B[Flask Web UI]
    A --> C[CLI Interface]
    B --> D[Project Runner]
    C --> D
    D --> E[AutoGen Agents]
    E --> F[Groq LLM]
    F --> E
    E --> D
    D --> A
```

---

## 🎯 Usage Examples

### Chain of Thought Reasoning

```python
# Ask complex questions and get step-by-step reasoning
Input: "What is the force if mass is 5kg and acceleration is 13m/s²?"

Output:
🧠 Reasoning Bot: Let me break this down step by step:
1. We need to use Newton's Second Law: F = m × a
2. Given: mass (m) = 5 kg, acceleration (a) = 13 m/s²
3. Calculation: F = 5 × 13 = 65 N
4. Therefore, the force is 65 Newtons
```

### Interview Simulation

```python
# Practice job interviews with AI
Interviewer: "Tell me about your experience with Python."
Interviewee: "I have 3 years of experience developing..."
Interviewer: "Can you explain a challenging project you worked on?"
```

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

- 🐛 Report bugs
- 💡 Suggest new features
- 🔧 Submit pull requests
- 📖 Improve documentation

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [Microsoft AutoGen](https://microsoft.github.io/autogen/) - Multi-agent framework
- [Groq](https://groq.com/) - Lightning-fast LLM inference
- [Flask](https://flask.palletsprojects.com/) - Web framework

---

<div align="center">

### 🌟 Star this repo if you find it useful!

**Built with ❤️ using AutoGen & Groq**

[![GitHub stars](https://img.shields.io/github/stars/yourusername/agentic-ai-projects?style=social)](https://github.com/yourusername/agentic-ai-projects)
[![GitHub forks](https://img.shields.io/github/forks/yourusername/agentic-ai-projects?style=social)](https://github.com/yourusername/agentic-ai-projects)

</div>
