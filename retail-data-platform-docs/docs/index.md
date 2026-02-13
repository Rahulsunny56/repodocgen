# Overview

This project provides an ETL pipeline to load retail data into a Postgres database.

## Key Features

- **ETL Pipeline**  
  The pipeline is implemented in Python and is designed to extract, transform, and load retail data into a Postgres database.  
  Example file: `pipelines/load_instacart_to_postgres.py`

- **SQL Scripts for Views and Indexes**  
  The repository includes SQL scripts to create views and indexes that support data analysis.  
  Important SQL files:  
  - `sql/indexes_and_views.sql`  
  - `sql/features_basket_affinity.sql`  
  - `sql/features_sku_velocity.sql`  
  - `sql/validate_view.sql`  
  - `sql/test_connection.sql`

- **MLflow Integration**  
  MLflow is set up for experiment tracking and model management. The MLflow server runs inside a Docker container and uses a SQLite backend store.

- **Docker Compose Orchestration**  
  Docker Compose is used to orchestrate the Postgres and MLflow services. The configuration is defined in `infra/docker-compose.yml` with the following services:  
  - **Postgres**  
    - Image: `postgres:15`  
    - Container name: `ric-postgres`  
    - Environment variables for user, password, and database  
    - Port mapping: `5433:5432`  
    - Persistent volume: `postgres_data`  
  - **MLflow**  
    - Image: `ghcr.io/mlflow/mlflow:v2.9.2`  
    - Container name: `ric-mlflow`  
    - Runs MLflow server with SQLite backend store and artifact root  
    - Port mapping: `5001:5000`  
    - Persistent volume: `mlflow_data`

## Summary

- This project provides an ETL pipeline to load retail data into a Postgres database.
- It includes SQL scripts for creating views and indexes to support data analysis.
- MLflow is set up for experiment tracking and model management.
- Docker Compose is used to orchestrate Postgres and MLflow services.