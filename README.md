# CM Agentic Workflow (Browser Automation)

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![CrewAI](https://img.shields.io/badge/CrewAI-Agentic%20Workflow-orange)
![Browser-Use](https://img.shields.io/badge/Browser--Use-Web%20Automation-green)
![MCP](https://img.shields.io/badge/MCP-Server%20Integration-purple)

## 🏥 Overview

**CM Agentic Workflow** is an AI-powered automation system designed to streamline healthcare workflows on the [OpenEMR](https://www.open-emr.org/) platform. It utilizes **CrewAI** to orchestrate intelligent agents that can navigate the web, interact with the OpenEMR interface, and perform complex tasks like patient creation, referral management, and data entry.

The system integrates with a **Model Context Protocol (MCP)** server to securely handle browser interactions and state management, ensuring robust and reliable automation.

## ✨ Key Features

-   **🤖 Intelligent Healthcare Professional Agent**: A dedicated agent trained to handle admission, discharge, and referral workflows.
-   **🌐 Browser-Use integration**: Uses advanced LLM vision and DOM interaction to "see" and "click" like a human user.
-   **🔌 MCP Server with SSE**: Custom MCP server implementation using Server-Sent Events (SSE) for real-time tool execution and communication.
-   **🐳 Dockerized Deployment**: Production-ready `Dockerfile` for easy deployment.
-   **🔒 Secure Configuration**: Environment-variable based configuration for secrets (no hardcoded keys).

## 🛠️ Tech Stack

-   **[CrewAI](https://crewai.com)**: For agent orchestration and task delegation.
-   **[Browser-Use](https://github.com/browser-use/browser-use)**: For controlling the browser using LLMs.
-   **[Model Context Protocol (MCP)](https://modelcontextprotocol.io/)**: For standardized tool interfaces.
-   **[Python](https://www.python.org/)**: Core language.
-   **[UV](https://github.com/astral-sh/uv)**: Blazing fast Python package manager.

## 🚀 Getting Started

### Prerequisites

-   Python 3.11 or higher
-   [UV](https://github.com/astral-sh/uv) (Recommended) or pip
-   Google Gemini API Key (or Azure OpenAI Key)

### Installation

1.  **Clone the repository** (if using git) or download the files.

2.  **Install dependencies**:
    ```bash
    uv sync
    # OR using pip
    pip install -r requirements.txt # (Determine requirements first)
    ```
    *Note: The project uses `pyproject.toml` so `uv sync` or `pip install .` is preferred.*

3.  **Configure Environment**:
    Copy `.env.example` to `.env` and fill in your details:
    ```bash
    cp .env.example .env
    ```
    
    **Required Variables**:
    -   `GOOGLE_API_KEY`: Your LLM provider key.
    -   `MCP_SERVER_URL`: Default is `http://localhost:8080`.
    -   `OPENEMR_URL`: URL of your OpenEMR instance.
    -   `OPENEMR_USER`: Your username.
    -   `OPENEMR_PASS`: Your password.

### 🏃‍♂️ Running the Application

#### Option 1: Local Execution

1.  **Start the MCP Server**:
    The server handles the browser interaction.
    ```bash
    python server/qa_sse_server.py
    ```
    *Keep this terminal open.*

2.  **Run the Agent Workflow**:
    In a new terminal:
    ```bash
    crewai run
    # OR
    python src/cm_agentic_workflow/main.py
    ```

#### Option 2: Docker

1.  **Build the image**:
    ```bash
    docker build -t cm-agentic-workflow .
    ```

2.  **Run the container**:
    ```bash
    docker run -p 8080:8080 --env-file .env cm-agentic-workflow
    ```

## 🏗️ Architecture

1.  **CrewAI Agent** (`src/cm_agentic_workflow/crew.py`):
    -   Receives a high-level goal (e.g., "Create a patient").
    -   Delegates tasks to the `Healthcare Professional` agent.
    
2.  **Tool Layer** (`src/cm_agentic_workflow/tools/mcp_tools.py`):
    -   Formats instructions into a standardized prompt.
    -   Sends requests to the MCP server via SSE.

3.  **MCP Server** (`server/qa_sse_server.py`):
    -   Receives tool calls.
    -   Spins up a `BrowserUseAgent` instance.
    -   Connects to the browser (headless or visible) and executes the steps on OpenEMR.
    -   Returns the result/logs back to the agent.

## 📂 Project Structure

```
├── server/
│   └── qa_sse_server.py    # MCP Server & Browser Logic
├── src/
│   └── cm_agentic_workflow/
│       ├── config/         # Agent & Task definitions (YAML)
│       ├── tools/          # MCP Tool bridges
│       ├── crew.py         # Main CrewAI orchestration
│       └── main.py         # Entry point
├── knowledge/              # (Optional) Data sources
├── Dockerfile              # Container definition
├── pyproject.toml          # Dependencies
└── .env                    # Secrets (Excluded from version control)
```

## ⚠️ Important Notes

-   **Data Privacy**: Ensure you are using test data (e.g., "John Doe") when running against a live or demo OpenEMR instance.
-   **Security**: Never commit your `.env` file.

## 🤝 Contributing

Contributions are welcome! Please ensure you use `uv sync` to update the lockfile when adding dependencies.

## 📄 License

[MIT](LICENSE)
