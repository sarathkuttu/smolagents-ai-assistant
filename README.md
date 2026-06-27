# 🤖 SmolAgents AI Assistant

> **A lightweight AI agent built with Hugging Face SmolAgents, Gemini 2.5 Flash, and Python for executing natural language tasks.**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![SmolAgents](https://img.shields.io/badge/SmolAgents-Latest-green)
![Gemini](https://img.shields.io/badge/LLM-Gemini%202.5%20Flash-orange)
![AI Agent](https://img.shields.io/badge/Architecture-AI%20Agent-red)

---

# 📖 Project Overview

This project demonstrates how to build a lightweight AI Agent using the Hugging Face SmolAgents framework together with Google Gemini 2.5 Flash.

The agent accepts natural language instructions, reasons about the request, executes the task, and returns an AI-generated response.

This implementation serves as a beginner-friendly introduction to AI Agent development using SmolAgents.

---

# ✨ Features

- SmolAgents Framework
- Gemini 2.5 Flash Integration
- Natural Language Task Execution
- CodeAgent Implementation
- Lightweight AI Agent
- Environment Variable Support
- Python-based Development

---

# 🏗 Solution Architecture

```text
              User Prompt
                    │
                    ▼
             SmolAgents CodeAgent
                    │
                    ▼
            Gemini 2.5 Flash LLM
                    │
          Reasoning & Task Execution
                    │
                    ▼
             AI Generated Response
```

---

# 🔄 Workflow

```text
User Request
      │
      ▼
CodeAgent
      │
      ▼
Gemini 2.5 Flash
      │
      ▼
Reasoning
      │
      ▼
Generated Answer
```

---

# 🛠 Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| SmolAgents | AI Agent Framework |
| Gemini 2.5 Flash | Large Language Model |
| python-dotenv | Environment Variables |

---

# 📂 Project Structure

```text
smolagents-ai-assistant/
│
├── main.py
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

---

# ▶ Getting Started

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file.

```text
GOOGLE_API_KEY=YOUR_API_KEY
```

---

## Run the Project

```bash
python main.py
```

---

# 📸 Screenshots

## AI Agent Execution

> *(Add Screenshot)*

---

## Generated Response

> *(Add Screenshot)*

---

# 📈 Current Status

| Module | Status |
|---------|--------|
| SmolAgents | ✅ |
| Gemini Integration | ✅ |
| CodeAgent | ✅ |
| Natural Language Tasks | ✅ |
| Python | ✅ |

---

# 🎯 Skills Demonstrated

- AI Agent Development
- SmolAgents Framework
- Gemini API Integration
- Prompt Engineering
- Python Programming
- LLM Integration

---

# 📚 Learning Outcomes

This project demonstrates:

- Building lightweight AI Agents
- Integrating Gemini with SmolAgents
- Understanding CodeAgent architecture
- Natural language task execution
- AI Agent workflows

---

# 🚀 Future Enhancements

## Version 1.1

- Tool Calling
- Calculator Tool
- Search Tool

---

## Version 1.2

- Streamlit UI
- Chat Interface
- Multi-turn Conversations

---

## Version 2.0

- Multi-Agent Collaboration
- Memory
- RAG Integration
- MCP Support

---

# 📄 License

This project is intended for learning, experimentation, demonstration, and portfolio purposes.

---

⭐ If you found this project useful, feel free to fork it and build upon it.

Built with ❤️ using Python, SmolAgents, and Gemini 2.5 Flash.