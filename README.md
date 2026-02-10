# Support Intel Platform - Data Engineering

## Overview

The Support Intel Platform is a comprehensive data engineering solution designed to process, transform, and analyze support ticket data. This project leverages modern data engineering tools to build an end-to-end pipeline from data ingestion to analytics and machine learning insights.

## Data Engineering Architecture

### Data Flow

1. **Data Ingestion**: Raw CSV data files (customers, tickets, agents, products, SLA policies) are loaded into the system
2. **ETL Processing**: Apache Airflow orchestrates Extract, Transform, Load operations
3. **Data Transformation**: DBT (Data Build Tool) transforms raw data into clean, modeled datasets
4. **Data Storage**: Processed data is loaded into Snowflake for analytics
5. **Data Quality**: Automated checks ensure data integrity
6. **Analytics & ML**: Transformed data supports reporting and machine learning models

### Key Components

#### Apache Airflow

- **Location**: `airflow/` directory
- **Purpose**: Workflow orchestration and scheduling
- **DAGs**:
  - `support_intel_pipeline.py`: Main pipeline with extract, transform, load, and quality checks
  - `elt_pipeline.py`: Focused ETL operations
  - `dbt_pipeline.py`: DBT transformation orchestration

#### DBT (Data Build Tool)

- **Location**: `dbt_support_intel/` directory
- **Purpose**: Data transformation and modeling
- **Models**:
  - **Staging**: Raw data cleaning (`stg_*` models)
  - **Intermediate**: Data enrichment (`int_*` models)
  - **Marts**: Business-ready dimensions and facts (`dim_*`, `fct_*` models)

#### Data Sources

- **Location**: `data/` directory
- **Files**:
  - `customers.csv`: Customer information
  - `tickets.csv`: Support ticket data
  - `agents.csv`: Support agent details
  - `products.csv`: Product catalog
  - `sla_policies.csv`: Service level agreements

#### Snowflake

- **Location**: `snowflake/` directory
- **Purpose**: Cloud data warehouse for storing transformed data

#### Machine Learning

- **Location**: `ml/` directory
- **Purpose**: Predictive analytics and insights from support data

#### Scripts

- **Location**: `scripts/` directory
- **Purpose**: Data generation, upload utilities, and maintenance scripts

## Technology Stack

- **Orchestration**: Apache Airflow
- **Transformation**: DBT
- **Storage**: Snowflake
- **Containerization**: Docker Compose
- **Programming**: Python
- **Version Control**: Git

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Python 3.8+
- Git

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/ghantasala-sr/Support_Intel.git
   cd support-intel-platform
   ```

2. Set up environment variables in `.env` file (referenced in .gitignore)

3. Start the services:

   ```bash
   docker-compose up -d
   ```

4. Access Airflow UI at `http://localhost:8080`

### Running Pipelines

- DAGs are automatically scheduled or can be triggered manually via Airflow UI
- DBT models run as part of the pipeline or can be executed independently

## Data Model

### Core Entities

- **Customers**: Client information and demographics
- **Tickets**: Support incidents with status, priority, and resolution details
- **Agents**: Support staff assignments and performance
- **Products**: Items requiring support
- **SLA Policies**: Service level agreements and response times

### Key Metrics

- Ticket resolution times
- Agent performance metrics
- Customer satisfaction indicators
- SLA compliance rates

## Development

### Adding New Data Sources

1. Place CSV files in `data/` directory
2. Create corresponding DBT staging models in `dbt_support_intel/models/staging/`
3. Update Airflow DAGs to include new extraction tasks

### Modifying Transformations

- Edit DBT models in `dbt_support_intel/models/`
- Test changes locally using `dbt run`
- Update DAG dependencies as needed

### Quality Assurance

- Data quality checks are integrated into the main pipeline
- Review logs in `airflow/logs/` for pipeline execution details
- DBT test results available in `dbt_support_intel/target/`

## Monitoring and Logging

- **Airflow Logs**: `airflow/logs/`
- **DBT Logs**: `dbt_support_intel/logs/`
- **Application Logs**: `logs/`

Monitor pipeline health through Airflow UI and set up alerts for failures.

## Contributing

1. Create a feature branch from `master`
2. Make changes following the established patterns
3. Test pipeline execution
4. Submit a pull request with detailed description
