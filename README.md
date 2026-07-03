# Streaming Analytics Data Pipeline
### Azure Near Real-Time Multi-Source Data Engineering Project

## Overview
This project collects data from 3 different sources (MySQL, REST API, and Files), processes it in near real-time using Azure Databricks, and shows the results in a Power BI dashboard.

## Architecture
See architecture/architecture_diagram.png

## Tech Stack
| Layer | Technology |
|-------|-----------|
| Source 1 | MySQL (On-Premise) |
| Source 2 | Fake Store REST API |
| Source 3 | Partner CSV Files |
| Orchestration | Azure Data Factory |
| File Trigger | Azure Event Grid |
| Processing | Azure Databricks (Delta Live Tables) |
| Storage | Azure Data Lake Gen2 |
| Serving | Azure Synapse Serverless SQL |
| Dashboard | Power BI |
| Security | Azure Key Vault |

## Data Flow
1. MySQL, API, and File data land in ADLS landing zone
2. Event Grid detects new files and triggers ADF pipeline
3. ADF triggers Databricks job
4. Databricks processes data through Bronze, Silver, Gold layers
5. Gold data is exported to ADLS
6. Synapse Serverless creates views on Gold data
7. Power BI shows live dashboard using DirectQuery

## Folder Structure
architecture/   - Architecture diagram and data flow 
src/            - Pipeline, notebook, and SQL details 
powerbi/        - Power BI dashboard file 
docs/           - Setup guide and documentation 
screenshots/    - Project screenshots

## Latency
End to end pipeline takes 5 to 10 minutes from data arrival to dashboard update.

## Setup
See docs/setup_guide.md for full setup steps.

## Security
All secrets are stored in Azure Key Vault. Azure Data Factory uses Managed Identity to access Key Vault and storage without any hardcoded passwords.
