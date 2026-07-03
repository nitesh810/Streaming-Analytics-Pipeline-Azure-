# Setup Guide

## Prerequisites
- Azure subscription
- MySQL installed locally
- Power BI Desktop
- Databricks workspace access

## Step 1 - Azure Resources
Create these resources in one resource group:
- Storage account (ADLS Gen2)
- Data Factory
- Databricks workspace (Premium tier)
- Synapse workspace
- Key Vault

## Step 2 - Storage Containers
Create these containers in the storage account:
- landing
- bronze
- silver
- gold
- checkpoints

## Step 3 - MySQL Setup
Run scripts in `src/source/mysql/` folder in order:
1. 01_create_database.sql
2. 02_create_tables.sql
3. 03_insert_sample_data.sql

## Step 4 - Key Vault Secrets
Add these secrets:
- mysql-password
- databricks-token
- adls-streaming-key

## Step 5 - ADF Setup
- Install Self-Hosted Integration Runtime for MySQL
- Create linked services for MySQL, ADLS, HTTP, Key Vault
- Recreate pipelines using details in src/ingestion/adf/pipelines.md
- Start Event Grid and Tumbling Window triggers

## Step 6 - Databricks Setup
- Enable Serverless compute
- Enable Unity Catalog
- Create external locations for each container
- Upload notebooks from `src/transformation/databricks/notebooks/`
- Create DLT pipeline in Triggered mode
- Create job to run DLT pipeline then export notebook

## Step 7 - Synapse Setup
Run SQL scripts in `src/serving/synapse/sql/` folder in order.

## Step 8 - Power BI
- Open Power BI Desktop
- Connect to Synapse Serverless SQL endpoint using DirectQuery
- Load all 4 views
- Build dashboard visuals
