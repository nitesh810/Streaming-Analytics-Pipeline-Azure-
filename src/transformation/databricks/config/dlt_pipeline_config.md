# DLT Pipeline Config

## Pipeline Name
dlt_streaming_pipeline

## Settings
| Setting | Value |
|---------|-------|
| Product edition | Advanced |
| Pipeline mode | Triggered |
| Compute | Serverless |
| Default catalog | dbw_streaming_pd |
| Default schema | streaming |

## Source Notebooks
- nb_dlt_bronze
- nb_dlt_silver
- nb_dlt_gold

## Job Setup
A separate job called `job_streaming_full_pipeline` runs two tasks in order:
1. run_dlt_pipeline - Runs the DLT pipeline above
2. export_to_adls - Runs nb_export_to_adls.py after DLT finishes

This job is triggered by ADF using a REST API call.
