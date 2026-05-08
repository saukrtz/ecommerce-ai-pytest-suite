# E-Commerce Sales Pipeline: AI-Generated Testing Suite

## Project Overview
This project demonstrates a production-grade approach to validating ETL (Extract, Transform, Load) pipelines using AI-powered unit testing. By leveraging **Groq's Llama 3.1 8b** model, we automate the generation of `pytest` cases for a Shopify-to-Snowflake sales transformation module.

## Domain: E-Commerce Analytics
In the retail sector, data integrity is paramount. A single null value in a `customer_id` or an unhandled currency conversion error can lead to millions in misreported revenue. This project focuses on the **Silver Layer** (Cleaned Data) of a Medallion Architecture.

## Architecture
- **Source**: Shopify API (Simulated Data)
- **Engine**: Python 3.11 with Pandas
- **Testing**: AI-Generated Pytest Suite (via Groq API)
- **Reporting**: Pytest-Cov (HTML Reports)
- **Target**: Snowflake Data Warehouse

## Key Features
- **Automated Test Generation**: Using LLMs to identify edge cases that developers might miss.
- **Data Quality Validation**: Ensuring mandatory fields and filling defaults for financial metrics.
- **Coverage Analytics**: Real-time reporting on code health.

## Getting Started
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set up Groq API key in `.env`.
3. Run the pipeline logic.
4. Generate tests using the AI agent.
5. Execute tests:
   ```bash
   pytest --cov=. --cov-report=html
   ```
