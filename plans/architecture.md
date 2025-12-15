# Architecture Plan: Multi-Agent "Colleague" System (GitHub API - Read Only)

## Overview
We will build a "Colleague Agent" system where a main **Orchestrator Agent** delegates tasks to specialized **Sub-Agents** (Code Reviewer, Architect, Product Owner).
**Key Feature**: The system allows the user to input a **GitHub Repository URL**. The system will interact with this repository via the **GitHub API** to perform analysis and answer questions.

**Note**: This is the "Read-Only" phase. Agents can read code and provide advice/snippets, but they cannot directly modify the repository or run tests.

## Core Components

### 1. Agents System (`src/agents/`)
We will create a modular Agent system using the OpenAI API.

*   **`BaseAgent`**: Generic class handling OpenAI client, history, and tool execution.
*   **Specialized Agents**:
    *   **Orchestrator (Manager)**:
        *   *Role*: Coordinates the team.
        *   *Tools*: `consult_reviewer`, `consult_architect`, `consult_product_owner`.
    *   **Code Reviewer (Developer)**:
        *   *Role*: Reviews code, finds bugs, explains logic.
        *   *Tools*: `github_read_file`, `github_list_files`, `github_search`.
    *   **Architect Agent**:
        *   *Role*: High-level structure analysis.
        *   *Tools*: `github_read_file`, `github_list_files`.
    *   **Product Owner Agent**:
        *   *Role*: Requirements & User Stories based on code.
        *   *Tools*: `github_read_file` (e.g. README.md).

### 2. Tools (`src/tools/`)
*   **GitHub Tools** (`src/tools/github.py`):
    *   `list_repo_files(repo_url, path)`: Lists files in a directory via API.
    *   `read_repo_file(repo_url, file_path)`: Fetches raw content of a file via API.
    *   `search_repo(repo_url, query)`: Searches for code/files in the repo.

### 3. Backend API (`main.py`)
*   **Endpoints**:
    *   `POST /agent/chat`: Handles the conversation.
    *   **State**: We need to store the "Current Repository URL" in the session/global state so tools know which repo to query.

### 4. Frontend UI (`ui/app.py`)
*   **Streamlit** application.
*   **Sidebar**:
    *   Input: `GitHub Repository URL`.
    *   Button: `Set Repository`.
*   **Main Area**:
    *   Chat Interface for talking to the "Colleague Agents".

## Directory Structure
```
project/
├── main.py              # FastAPI app
├── ui/
│   └── app.py           # Streamlit app
├── src/
│   ├── agents/
│   │   ├── base.py
│   │   ├── definitions.py
│   │   └── manager.py
│   └── tools/
│       └── github.py    # GitHub API tools
├── requirements.txt
└── README.md
```

## Execution Flow
1.  **User** enters GitHub URL in Streamlit (e.g., `https://github.com/fastapi/fastapi`) and clicks "Set".
2.  **FastAPI** stores this URL.
3.  **User** types: "Explain how the dependency injection works in main.py".
4.  **Orchestrator** consults **Code Reviewer**.
5.  **Code Reviewer**:
    *   Calls `github_list_files` to find `main.py`.
    *   Calls `github_read_file` to get content.
    *   Explains the code to the Manager.
6.  **Manager** relays the explanation to the user.