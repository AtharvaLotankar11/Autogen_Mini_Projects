# Autogen Multi-Agent Projects

A collection of AI-powered multi-agent projects using Microsoft's Autogen framework with Groq LLM integration.

## 🚀 Projects Overview

### 1. CoT & ReAct Reasoning Bot
- **Location**: `projects/cot_react/`
- **Description**: Chain of Thought and ReAct reasoning assistant
- **Features**: Step-by-step problem solving, action suggestions

### 2. Human-AI Chat
- **Location**: `projects/human_chat/`
- **Description**: Simple conversational AI assistant
- **Features**: Interactive chat interface, helpful responses

### 3. Interview Simulation
- **Location**: `projects/interview_bot/`
- **Description**: AI interviewer and interviewee simulation
- **Features**: Professional job interview practice, realistic dialogue

### 4. Comedy Bot Battle
- **Location**: `projects/comedy_bot/`
- **Description**: Two AI comedians having a joke battle
- **Features**: Humorous interactions, creative joke chains

### 5. Web Generator Bot
- **Location**: `projects/web_bot/`
- **Description**: Multi-agent website generator with Firebase integration
- **Features**: Bootstrap HTML generation, image integration, styling, content creation

## 🛠️ Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Environment Configuration
Create a `.env` file in the root directory:
```
AUTOGEN_API_KEY=your_groq_api_key_here
```

### 3. Firebase Setup (Optional - for Web Bot)
- Replace `projects/web_bot/firebase_key.json` with your actual Firebase service account key
- Update the database URL in `web_bot.py`

### 4. Run Projects
```bash
python run_project.py
```

## 📁 Project Structure
```
├── .env                          # Environment variables
├── requirements.txt              # Python dependencies
├── run_project.py               # Main runner script
├── README.md                    # This file
└── projects/
    ├── cot_react/
    │   └── cot_react.py
    ├── human_chat/
    │   └── human_chat.py
    ├── interview_bot/
    │   └── interview_bot.py
    ├── comedy_bot/
    │   └── comedy_bot.py
    └── web_bot/
        ├── web_bot.py
        ├── firebase_key.json
        └── generated_sites/        # Generated websites
```

## 🔧 Requirements
- Python 3.8+
- Groq API key
- Internet connection
- Firebase account (optional, for web bot)

## 🚨 Troubleshooting

### Common Issues:
1. **API Key Error**: Ensure your Groq API key is correctly set in `.env`
2. **Import Errors**: Run `pip install -r requirements.txt`
3. **Firebase Issues**: Check your Firebase configuration and credentials
4. **Rate Limits**: The web bot includes rate limit handling with automatic retries

### Error Handling:
- All projects include proper error handling
- Rate limiting protection for API calls
- Graceful fallbacks for missing dependencies

## 📝 Usage Examples

### Running Individual Projects:
```bash
# CoT Reasoning Bot
python projects/cot_react/cot_react.py

# Human Chat
python projects/human_chat/human_chat.py

# Interview Simulation
python projects/interview_bot/interview_bot.py

# Comedy Battle
python projects/comedy_bot/comedy_bot.py

# Web Generator
python projects/web_bot/web_bot.py
```

## 🤝 Contributing
Feel free to extend these projects or add new ones following the same structure.

## 📄 License
MIT License - Feel free to use and modify as needed.