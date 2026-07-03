# Transformation

This folder has Databricks notebooks used in the Delta Live Tables pipeline.

## Notebooks
- nb_dlt_bronze.py - Reads raw data from all 3 sources
- nb_dlt_silver.py - Combines and cleans data into one table
- nb_dlt_gold.py - Creates business summary tables
- nb_export_to_adls.py - Copies gold tables to ADLS for Synapse

## Pipeline
All notebooks run inside one Delta Live Tables pipeline called `dlt_streaming_pipeline`. See `config/dlt_pipeline_config.md` for setup details.
