text
# AI Anti-Disinformation Guardian

**Multi-Agentic Misinformation Detection and Fact-Checking Dashboard**  
Combining FastAPI backend, Agentic AI via A2A Protocol, and a modern React/Chakra UI frontend.

---

## 🚀 Overview

This project leverages next-generation agentic AI patterns to detect and analyze misinformation in online text content. Users can paste any social media post, article excerpt, or news headline for live, multi-step risk assessment and fact verification.

The system uses advanced agent orchestration (A2A Protocol & MCP), making it resilient against evolving threats and more reliable than traditional single-model detectors.

---

## 🧠 Key Features

- **Agentic Orchestration (A2A)**: Multiple specialized agents communicate, collaborate, and validate content to deliver defense-in-depth against disinformation.
- **Real-Time Risk Scores**: Analyze pasted content for risk of misinformation with clear color-coded scoring.
- **Explainable Fact-Check Results**: Fact and claim verification powered by modular agents.
- **Beautiful Responsive Dashboard**: Built in React 19 + Chakra UI, fully functional on all devices.
- **Open Source & Easy to Extend**: Modular Python and JS codebases, ready for custom agents and integrations.

---

## 🔬 Technologies Used

- **FastAPI**: Lightning-fast Python backend (REST endpoints for agentic orchestration)
- **React**: Frontend library (React 19, Vite for dev speed)
- **Chakra UI**: Responsive components and design system
- **A2A Protocol**: Agent-to-Agent communication and task delegation for robust analysis
- **MCP (Main Control Point)**: Coordinates agent tasking and consensus
- **Docker (optional)**: For easy deployment

---

## 📊 How It Works

1. **User Input**: Paste any content (tweet, headline, blog) into the dashboard.
2. **Agentic Analysis**: The FastAPI MCP forwards content to agent chains (content analyzer, fact checker, more).
3. **A2A Protocol**: Agents pass subtasks and findings to each other, mimicking expert collaboration.
4. **Result Presentation**: UI shows risk score, color-coded badges, and detailed fact-check verdicts.

---

## 📝 Research Value

This project demonstrates the power and flexibility of multi-agent systems and A2A architectures for combating disinformation and fake news.  
Perfect for thesis, academic defense, or portfolio submission.

---

## 📦 Project Structure

ai-disinformation-guardian/
├── a2a_protocol/ # MCP and agent code (Python)
├── main.py # FastAPI backend entrypoint
├── frontend/ # React + Chakra UI dashboard
├── requirements.txt # Backend dependencies
├── README.md # This file
text

---

## ▶️ Getting Started

### 1. Clone the Repo

git clone https://github.com/Ayush1Deshmukh/AI-Anti-Disinformation-Guardian.git
cd AI-Anti-Disinformation-Guardian
text

### 2. Run the Backend (FastAPI)

pip install -r requirements.txt
uvicorn main:app --reload
text

### 3. Run the Frontend (React)

cd frontend
npm install
npm run dev
text
Visit [http://localhost:5173](http://localhost:5173) in your browser.

---

## ⚡️ Demo

![Demo Screenshot](demo/screenshot.png)  
_Real-time analyzer and fact-checking dashboard UI_

---

## 💡 About Agentic AI, A2A & MCP

- **Agentic AI**: Uses multiple specialized agents working as a team for deeper, more trustworthy analysis.
- **A2A Protocol**: Agents communicate in a chain, passing knowledge and tasks to improve overall system reliability.
- **MCP**: The main coordinator gives each agent its subtask and collects results for consensus.

---

## 🌟 Contributors

- [Ayush Deshmukh](mailto:ayushdeshmukh@example.com) — Lead developer & researcher

---

## 🏆 License

MIT License

---

## 📚 References & Research

- [Multi-Agent Architectures in AI](https://arxiv.org/abs/agentic-ai)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Chakra UI](https://chakra-ui.com/)

---
