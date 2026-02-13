# Architecture

## Overview

This project leverages containerization and data orchestration to support a robust analytics and machine learning workflow.

- **Docker Compose orchestrates Postgres and MLflow containers.**  
  The `infra/docker-compose.yml` file defines two main services:
  - **Postgres**: Runs Postgres 15 with a dedicated database and user for retail data.
  - **MLflow**: Runs the MLflow server to track machine learning experiments and artifacts.

## Components

### Postgres Database

- The Postgres container is configured with:
  - User: `retail_user`
  - Password: `retail_pass`
  - Database: `retail_db`
  - Port mapping: Host `5433` to container `5432`
  - Persistent storage via Docker volume `postgres_data`

### MLflow Server

- The MLflow container runs version 2.9.2 with:
  - Backend store using a local SQLite database (`mlflow.db`)
  - Artifact storage at `/mlruns` volume (`mlflow_data`)
  - Exposes port `5001` on the host mapped to `5000` in the container
  - Command to start the MLflow server:
    ```bash
    mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root /mlruns --host 0.0.0.0 --port 5000
    ```

### ETL Pipeline

- **ETL pipeline loads data into Postgres database.**  
  The script `pipelines/load_instacart_to_postgres.py` is responsible for extracting, transforming, and loading data into the Postgres database.

### SQL Scripts

- **SQL scripts define views and indexes to support analytics.**  
  The `sql/` directory contains multiple SQL files such as:
  - `indexes_and_views.sql`
  - `features_basket_affinity.sql`
  - `features_sku_velocity.sql`
  - `validate_view.sql`
  - `test_connection.sql`

  These scripts create views and indexes that optimize query performance and enable feature engineering for analytics.

### MLflow Tracking

- **MLflow server tracks machine learning experiments and artifacts.**  
  MLflow is used to log experiments, parameters, metrics, and artifacts, facilitating reproducibility and model management.

## Summary

- Docker Compose manages the lifecycle of Postgres and MLflow containers.
- The ETL pipeline ingests data into Postgres.
- SQL scripts enhance the database with views and indexes for analytics.
- MLflow provides experiment tracking and artifact storage.

```mermaid
flowchart LR
    subgraph Docker Compose
      Postgres[Postgres DB]
      MLflow[MLflow Server]
    end
    ETL[Python ETL Script]
    User[User / Data Scientist]

    User --> ETL
    ETL --> Postgres
    User --> MLflow
    MLflow --> Postgres
```
