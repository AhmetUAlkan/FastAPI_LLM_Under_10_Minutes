# 🤖 Colleague Agent (AI-Powered Dev Team)

A Multi-Agent System where AI agents (Developer, Architect, Product Owner) act as your virtual colleagues to analyze, explain, and review GitHub repositories.

Built with **FastAPI** (Backend) and **Streamlit** (Frontend).

---

## 🚀 Developed with AI
This project was developed using **Gemini 3.0 Pro** and **Roo Code**, showcasing the power of LLM-assisted software development.

---

## 📦 Features

*   **Multi-Agent Architecture:**
    *   **Manager Agent:** The orchestrator that understands your intent and delegates tasks.
    *   **Developer Agent:** Analyzes code, finds bugs, and explains implementation details.
    *   **Architect Agent:** Reviews project structure and design patterns.
    *   **Product Owner Agent:** Explains business value and requirements from code.
*   **GitHub Integration:** Connect to any public GitHub repository to analyze its code.
*   **Real-Time Transparency:** Watch the agents "think" and call tools in real-time via the UI.
*   **Tool Use (Function Calling):** Agents use real tools to browse files and read code.

## 🛠️ Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/colleague-agent.git
    cd colleague-agent
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set Environment Variables:**
    ```bash
    export OPENAI_API_KEY="your-openai-key"
    export GITHUB_TOKEN="your-github-token" # Recommended for higher rate limits
    ```

## ▶️ Running the App

You can run both the Backend and Frontend with a single command:

```bash
make run
```

*   **Frontend (UI):** [http://localhost:8501](http://localhost:8501)
*   **Backend (API):** [http://localhost:8000/docs](http://localhost:8000/docs)

## 💡 How to Use

1.  Open the Streamlit UI.
2.  Enter a GitHub Repository URL (e.g., `https://github.com/psf/requests`) in the sidebar.
3.  Click **"Set Repository"**.
4.  Chat with your new colleagues!
    *   *Try asking:* "How does the session management work?"
    *   *Try asking:* "Is the project structure scalable?"
    *   *Try asking:* "What are the main features of this library?"

---

## 📄 License
MIT License
