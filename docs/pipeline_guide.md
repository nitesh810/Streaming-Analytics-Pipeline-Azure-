# Pipeline Guide

## Master Pipeline: pl_master_orchestrator

### Activities in Order
1. **run_mysql_pipeline** - Runs MySQL incremental copy
2. **run_api_pipeline** - Runs API data pull
3. **trigger_databricks_job** - Starts Databricks job using REST API
4. **poll_job_status** - Loops every 30 seconds to check job status
5. **if_success_or_fail** - Checks final result
   - True: Pipeline done
   - False: Runs alert_on_failure

### Triggers
| Trigger | Type | Frequency |
|---------|------|-----------|
| trigger_event_grid | Storage event | Instant on file arrival |
| trigger_tumbling_streaming | Tumbling window | Every 5 minutes |

## MySQL Pipeline: pl_mysql_incremental

### Activities
1. **get_watermark** - Reads last run time from watermark table
2. **copy_mysql_to_landing** - Copies only new rows since last run
3. **update_watermark** - Updates watermark to current time

## API Pipeline: pl_api_to_landing

### Activities
1. **copy_api_to_landing** - Calls Fake Store API and saves JSON to ADLS

## Databricks Job: job_streaming_full_pipeline

### Tasks
1. **run_dlt_pipeline** - Runs Delta Live Tables pipeline
2. **export_to_adls** - Runs after DLT completes, copies gold tables to ADLS
