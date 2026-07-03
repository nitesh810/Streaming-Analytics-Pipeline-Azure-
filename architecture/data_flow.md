# Data Flow

## Overview
This project collects data from 3 sources, processes it with Databricks, and shows results in Power BI.

## Sources
1. MySQL - Order data from on-premise database
2. REST API - Product data from Fake Store API
3. Files - Partner sales data in CSV format

## Step by Step Flow

### Step 1 - Data Lands in ADLS
- MySQL data is copied by ADF using watermark logic (only new rows)
- API data is pulled by ADF HTTP connector
- Files are uploaded directly to ADLS

All data lands in the `landing` container:
- landing/mysql/orders/ 
- landing/api/products/ 
- landing/files/

### Step 2 - Event Trigger
- Azure Event Grid detects new file in landing container
- Event Grid triggers ADF pipeline instantly
- Backup: Tumbling Window trigger runs every 5 minutes

### Step 3 - ADF Master Pipeline
- Runs MySQL pipeline and API pipeline in parallel
- Triggers Databricks job
- Waits until Databricks job finishes (Until loop)
- Checks if job succeeded or failed (If Condition)

### Step 4 - Databricks Processing (Bronze)
- Reads new files using Auto Loader
- Creates 3 bronze tables:
  - bronze_mysql_orders
  - bronze_api_products
  - bronze_files_sales

### Step 5 - Databricks Processing (Silver)
- Combines all 3 bronze tables into one
- Removes duplicate orders
- Standard column names for all sources
- Table name: silver_unified_orders

### Step 6 - Databricks Processing (Gold)
- Creates 4 summary tables:
  - gold_orders_summary
  - gold_revenue_by_category
  - gold_revenue_by_hour
  - gold_revenue_by_source

### Step 7 - Export to ADLS
- Gold tables are stored in Unity Catalog
- Export notebook copies gold tables to ADLS gold container
- This makes data available for Synapse

### Step 8 - Synapse Views
- Synapse Serverless reads gold Delta files
- Creates 4 SQL views for Power BI

### Step 9 - Power BI Dashboard
- Power BI connects to Synapse using DirectQuery
- Dashboard always shows latest data

## Time Taken
Full pipeline takes about 5 to 10 minutes from data arrival to dashboard update.
