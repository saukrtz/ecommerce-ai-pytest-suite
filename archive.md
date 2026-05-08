# Project Archive: E-Commerce Sales Pipeline Testing
**Role:** Senior Data Engineer / Solution Architect
**Model used:** Groq Llama 3.1 8b

---

## [Iteration 1] Initialization & Scaffolding
**Date:** 2026-05-08
**Status:** Completed ✅

### 1. Project Requirements & Objective
The goal was to implement a robust unit testing suite for an e-commerce ETL pipeline. The focus was on the **Silver Layer** transformation where raw Shopify data is sanitized for Snowflake ingestion. 

### 2. Architectural Decisions
- **Framework Selection**: `pytest` was chosen over `unittest` for its scalability, fixture support, and rich ecosystem (e.g., `pytest-cov`).
- **Data Handling**: `pandas` is utilized for efficient vector-based cleaning of tabular sales data.
- **AI Strategy**: Instead of manual test writing, we developed a `generate_tests.py` agent to interface with **Groq's Llama 3.1 8b** for automated test generation.
- **Environment Management**: Utilizing a centralized virtual environment located at `/Users/as-mac-1224/Documents/genai/data_pipeline/.venv` to ensure dependency consistency across the pipeline.

### 3. Steps Taken
- Created project structure: `ecommerce-pipeline/`, `pipeline/`, `tests/`.
- Initialized `README.md` with project vision and architecture.
- Created `.gitignore` to protect sensitive environment variables (excluding `.env`).
- Implemented `pipeline/sales_transform.py` with robust null handling and data sanitization logic.
- Developed `generate_tests.py`, an AI Agent script to automate the testing lifecycle.
- Executed `generate_tests.py` using **Groq's Llama 3.1 8b**, successfully generating a dynamic test suite.
- Refactored the AI-generated `tests/test_sales_transform.py` to fix module import paths and ensure execution compatibility.
- Identified and integrated the production `.venv` path for reliable script execution.

### 4. Problems Faced & Resolutions
- **Problem**: API Key security. 
- **Resolution**: Implemented `.gitignore` rules and established a strategy to read the key from a secure path (`day5/.env`).
- **Problem**: Expired Groq API Key during initial generation attempt.
- **Resolution**: Validated the `.env` configuration and successfully regenerated the tests upon key refresh.
- **Problem**: `pytest` binary missing from `.venv/bin`.
- **Resolution**: Pivoted to using `python3 -m pytest` to execute the testing module directly through the interpreter.
- **Problem**: AI-generated tests failed due to overlapping null values in fixtures (dropped rows caused assertion errors).
- **Resolution**: Refactored `tests/test_sales_transform.py` to use independent rows for null ID vs. null sales, ensuring each cleaning step is verified accurately.

### 5. Design Patterns
- **Medallion Architecture**: Focusing on the transition to the Silver Layer (Cleansing).
- **Idempotency**: The cleaning logic is designed to be idempotent.
- **AI-Augmented Testing**: Automating TDD cycles via LLMs.

---
