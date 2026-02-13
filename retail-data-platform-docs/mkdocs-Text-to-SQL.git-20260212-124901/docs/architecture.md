# Architecture

## Directed Graph Workflow

The system is designed around a directed graph workflow consisting of the following nodes:

- **Schema Reasoning**  
  Extracts and analyzes the database schema to understand tables, columns, and relationships.

- **SQL Generation**  
  Converts the natural language input into an appropriate SQL query using LLM integration.

- **SQL Validation**  
  Validates the generated SQL for correctness and syntax before execution.

- **SQL Execution**  
  Executes the validated SQL query against the PostgreSQL database.

- **Column Type Extraction**  
  Extracts metadata about column types from query results to assist in downstream processing.

- **Visualization Selection**  
  Determines the most suitable visualization type based on the query results and column metadata.

- **Error Handling**  
  Handles errors at any stage in the workflow, including recovery and fallback strategies.

## Optimizations

Several optimizations are implemented to improve performance, reliability, and user experience:

- **Schema Extraction**  
  Extracts only relevant portions of the database schema to reduce prompt size and improve LLM efficiency.

- **Query Preprocessing**  
  Normalizes common terms and patterns in user queries (e.g., mapping "movies" to "films") to enhance SQL generation accuracy.

- **Fallback Mechanisms**  
  Includes rule-based fallback strategies for common query types when LLM-generated SQL fails or is insufficient.

- **Timeout Handling**  
  Implements robust timeout mechanisms to handle latency or unresponsiveness from the LLM or database.

- **Error Recovery**  
  Sophisticated error handling with automatic correction attempts and retries to ensure smooth user experience.

---

*This architecture enables a modular, robust, and efficient natural language to SQL system leveraging LangGraph workflows and Python-based components.*

```mermaid
flowchart LR
    A[Schema Reasoning] --> B[SQL Generation]
    B --> C[SQL Validation]
    C --> D[SQL Execution]
    D --> E[Column Type Extraction]
    E --> F[Visualization Selection]
    F --> G[Error Handling]
    G --> B
    G --> D
```
