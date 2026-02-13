# Overview

This project implements a natural language to SQL query system for a PostgreSQL database containing the Pagila/IMDB dataset. It uses LangGraph to define an agentic workflow that processes natural language questions, converts them to SQL, and returns meaningful results with visualizations.

## Key Features

- **Natural Language Understanding**: Ask questions in plain English.
- **SQL Generation**: Translates questions to appropriate SQL queries.
- **Schema Analysis**: Automatically analyzes database schema to understand tables and relationships.
- **Pattern Recognition**: Identifies common query patterns for reliable SQL generation.
- **Error Handling**: Robust validation and error correction.
- **Visualization**: Automatically selects appropriate visualizations based on result data.
- **IMDB-themed UI**: Dark mode interface with IMDB-style design.
- **Query History**: Track past questions and reuse them with a single click.

## Technology Stack

- Python (no FastAPI, Flask, Docker, or Airflow used)
- Streamlit frontend for UI (found in `app/`)
- LangGraph for workflow orchestration
- PostgreSQL as the database backend

## Project Structure Highlights

- `app/`: Streamlit frontend for the SQL agent
- `postgresql_agent/`: Core agent implementation
  - `my_agent/`: LangGraph agent modules
    - `LangGraphAgent.py`: Main LangGraph workflow implementation
    - `DatabaseManager.py`: PostgreSQL connection and query execution
    - `LLMManager.py`: Large Language Model integration for SQL generation
    - `visualization/`: Utilities for result visualization

## Setup and Installation

### Prerequisites

- Python 3.9+
- PostgreSQL database with Pagila/IMDB dataset
- Hugging Face API token (optional)

### Installation Steps

```bash
git clone https://github.com/yourusername/datavisualization_langgraph.git
cd datavisualization_langgraph
pip install -r postgresql_agent/requirements.txt
```

### Configuration

Set environment variables in `postgresql_agent/.env`:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=pagila
DB_USER=your_user
DB_PASSWORD=your_password
HF_TOKEN=your_huggingface_token  # Optional
```

### Running the Application

Run the app using the provided script:

```bash
./run_app.sh
```

Or run directly with Streamlit:

```bash
streamlit run app/app.py
```

## Usage

1. Enter your natural language question in the text area.
2. Click **Execute Query** to process your request.
3. View the generated SQL and query results.
4. Explore the visualizations generated from your data.
5. Access previous queries from the history section in the sidebar.

## Example Queries

- "Show me 5 comedy films"
- "Which actor has appeared in the most films?"
- "Show me the customer who spent the most money on rentals"
- "What is the average length of horror films?"
- "Find films that have never been rented"
- "Show me rental counts by month in 2005"

---

*This overview is based on the project documentation and source files found in the repository.*