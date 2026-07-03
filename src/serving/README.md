# Serving

This folder has SQL scripts to set up Synapse Serverless SQL views on top of gold Delta tables.

## Order to Run
1. 01_create_database.sql
2. 02_create_master_key.sql
3. 03_create_credential.sql
4. 04_create_external_datasource.sql
5. 05_create_views.sql

## Result
4 views are created that Power BI can query directly using DirectQuery.
