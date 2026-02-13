# Repo Structure

This document provides an overview of the key files and directories in the repository, highlighting their purpose and role within the project.

## Key Files and Directories

- **`infra/docker-compose.yml`**  
  Docker Compose configuration for Postgres and MLflow.  
  Defines services for:
  - **Postgres**: PostgreSQL 15 database with user `retail_user`, password `retail_pass`, and database `retail_db`. Exposes port `5433` on the host mapped to `5432` in the container. Data persisted in a Docker volume `postgres_data`.
  - **MLflow**: MLflow server running version 2.9.2, exposing port `5001` on the host mapped to `5000` in the container. Uses SQLite backend store and stores artifacts in a Docker volume `mlflow_data`.

- **`pipelines/load_instacart_to_postgres.py`**  
  Python ETL script to load Instacart data into the Postgres database.  
  This script is responsible for extracting, transforming, and loading data into the `retail_db`.

- **`sql/`**  
  Directory containing SQL scripts used throughout the project. Includes scripts for:
  - Views
  - Indexes
  - Validation
  - Feature engineering  
  Example files include:
  - `validate_view.sql`
  - `indexes_and_views.sql`
  - `features_basket_affinity.sql`
  - `test_connection.sql`
  - `features_sku_velocity.sql`

- **`retail_postgres.session.sql`**  
  Possibly a session or schema-related SQL file.  
  Exact purpose is not explicitly documented but likely contains session setup or schema definitions for the Postgres database.

- **`.gitignore`**  
  Git ignore rules to exclude files and directories from version control.  
  Typical usage includes ignoring environment files, Python cache files, Docker artifacts, and other temporary or sensitive files.

## Summary

This repository leverages Python and Docker to manage data workflows involving a Postgres database and MLflow tracking server. The structure supports ETL pipelines, SQL-based data transformations, and containerized service orchestration.