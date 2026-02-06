# Restaurant AI Assistant

An intelligent analytical tool designed to assist restaurant managers in making data-driven decisions. This FastAPI-based application leverages OpenAI's GPT-4o to answer questions about sales data, analyze trends, and provide actionable insights.

## Features

-   **Natural Language Queries:** Ask questions like "What are the top 5 selling items?" or "Which ingredients should I reorder?".
-   **Automated Data Cleaning:** Automatically processes raw sales data on startup.
-   **Interactive Dashboard:** Simple web interface to view data and interact with the AI agent.
-   **LangChain Integration:** Uses advanced agentic workflows to interpret and analyze data accurately.

## Prerequisites

-   Python 3.11.x
-   [OpenAI API Key](https://platform.openai.com/api-keys)

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd restaurant-ai-fastapi
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate

    # macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Environment Setup:**
    Create a `.env` file in the root directory and add your OpenAI API key:
    ```env
    OPENAI_API_KEY=your_api_key_here
    ```

## Usage

1.  **Start the Server:**
    You can use the provided batch script (Windows) or run uvicorn directly.

    **Using `run.bat` (Windows):**
    ```batch
    run.bat
    ```

    **Using Command Line:**
    ```bash
    uvicorn app.main:app --reload
    ```

2.  **Access the Application:**
    Open your web browser and navigate to:
    `http://127.0.0.1:8000`

3.  **Interact:**
    -   View the sample sales data on the homepage.
    -   Use the "Ask AI" input to query your data.

## Project Structure

```
restaurant-ai-fastapi/
├── app/
│   ├── main.py            # Application entry point
│   ├── llm_router.py      # AI Agent configuration
│   ├── data_cleaning.py   # Data processing logic
│   └── analytics_tools.py # Analysis tools for the agent
├── data/                  # Data storage
├── templates/             # HTML templates
├── .env                   # Environment variables
├── requirements.txt       # Project dependencies
└── run.bat                # Startup script
```
