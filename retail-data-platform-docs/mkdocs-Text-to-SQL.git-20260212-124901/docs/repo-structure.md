# Repo Structure

This repository is organized to support a natural language to SQL query system with a Streamlit frontend and a core LangGraph-based SQL agent backend.

## Top-Level Directories

- **app/**  
  Streamlit frontend for the SQL agent.

- **postgresql_agent/**  
  Core agent implementation.

  - **my_agent/**  
    LangGraph agent modules including:
    - `LangGraphAgent.py`: Main workflow implementation using LangGraph.
    - `DatabaseManager.py`: Handles PostgreSQL connection and SQL execution.
    - `LLMManager.py`: Integrates large language models (LLMs) for SQL generation.
    - `visualization/`: Utilities for result visualization.

## Important Files

- `README.md`  
  Provides an overview of the project, features, setup instructions, usage, architecture, and troubleshooting.

- `postgresql_agent/requirements.txt`  
  Lists all Python dependencies required for the project.

- `run_app.sh`  
  Script to run the application.

- `app/app.py`  
  Entry point for the Streamlit frontend.

- Various Python modules under `postgresql_agent/my_agent/` implementing the core logic and workflow.

## Summary

```
app/: Streamlit frontend for the SQL agent.
postgresql_agent/: Core agent implementation.
postgresql_agent/my_agent/: LangGraph agent modules including LangGraphAgent.py (main workflow), DatabaseManager.py (PostgreSQL connection and execution), LLMManager.py (LLM integration for SQL generation), and visualization utilities.
```