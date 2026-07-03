# Architecture

## Project Name
Streaming Analytics Pipeline - Near Real-Time Multi-Source Data Pipeline

## Goal
Collect data from 3 different sources and show near real-time insights in Power BI.

## Sources
| Source | Type | Method |
|--------|------|--------|
| MySQL | Database | ADF incremental copy with watermark |
| Fake Store API | REST API | ADF HTTP connector |
| Partner Files | CSV | Direct upload to ADLS |

## Layers

### Landing Zone
Raw files from all 3 sources land here before processing.

### Bronze Layer
Raw data read by Databricks Auto Loader. One table per source.

### Silver Layer
All 3 sources combined into one clean table. Duplicates removed.

### Gold Layer
Business ready tables with aggregations by category, hour, and source.

## Tools Used
| Purpose | Tool |
|---------|------|
| Orchestration | Azure Data Factory |
| File Trigger | Azure Event Grid |
| Processing | Azure Databricks (Delta Live Tables) |
| Storage | Azure Data Lake Gen2 |
| Serving | Azure Synapse Serverless SQL |
| Dashboard | Power BI |
| Secrets | Azure Key Vault |

## Why Serverless
Databricks Serverless compute starts only when needed and stops after the job finishes. This saves cost compared to keeping a cluster running all the time.

## Why Event Grid
Event Grid detects new files in seconds. This makes the pipeline near real-time instead of waiting for a fixed schedule.
