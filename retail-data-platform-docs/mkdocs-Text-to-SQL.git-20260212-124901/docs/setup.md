# Setup

## Prerequisites

- Python 3.9+
- PostgreSQL database with Pagila/IMDB dataset
- Hugging Face API token (optional)

## Installation Steps

1. Clone the repository:

    ```bash
    git clone https://github.com/yourusername/datavisualization_langgraph.git
    cd datavisualization_langgraph
    ```

2. Install required packages from `postgresql_agent/requirements.txt`:

    ```bash
    pip install -r postgresql_agent/requirements.txt
    ```

3. Configure environment variables in `postgresql_agent/.env`:

    ```
    DB_HOST=localhost
    DB_PORT=5432
    DB_NAME=pagila
    DB_USER=your_user
    DB_PASSWORD=your_password
    HF_TOKEN=your_huggingface_token  # Optional
    ```

## Running the Application

Run the application using the provided script:

```bash
./run_app.sh
```

Alternatively, run directly with Streamlit:

```bash
streamlit run app/app.py
```