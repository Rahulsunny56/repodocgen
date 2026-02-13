# Setup

## Starting Services with Docker Compose

Use Docker Compose to start the Postgres and MLflow containers:

```bash
docker-compose -f infra/docker-compose.yml up -d
```

## Postgres Configuration

- Postgres runs on port **5433** (mapped from container port 5432).
- User: `retail_user`
- Database: `retail_db`
- Data persistence is configured via a Docker volume named `postgres_data`.

## MLflow Server Configuration

- MLflow server is accessible on port **5001** (mapped from container port 5000).
- MLflow uses a SQLite backend store (`mlflow.db`) inside the container.
- MLflow runs and artifacts are persisted using a Docker volume named `mlflow_data`.

## Data Loading

- The Python ETL script to load data into Postgres is located at:

  ```
  pipelines/load_instacart_to_postgres.py
  ```

- Run the script using Python to load Instacart data into the Postgres database.  
  (Specific usage instructions are not found in the repo.)