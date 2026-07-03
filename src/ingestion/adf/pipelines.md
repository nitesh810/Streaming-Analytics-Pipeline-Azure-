# ADF Pipelines

## pl_mysql_incremental
Copies only new or changed rows from MySQL using watermark logic.

**Activities:**
1. get_watermark - Reads last run time from watermark table
2. copy_mysql_to_landing - Copies new rows to ADLS
3. update_watermark - Updates watermark to current time

**Source:** MySQL orders table
**Destination:** landing/mysql/orders/

---

## pl_api_to_landing
Pulls product data from Fake Store API.

**Activities:**
1. copy_api_to_landing - Calls API and saves JSON to ADLS

**Source:** https://fakestoreapi.com/products
**Destination:** landing/api/products/

---

## pl_master_orchestrator
Main pipeline that runs everything in order.

**Activities:**
1. run_mysql_pipeline - Runs pl_mysql_incremental
2. run_api_pipeline - Runs pl_api_to_landing (runs in parallel with step 1)
3. trigger_databricks_job - Starts Databricks job using REST API call
4. poll_job_status - Checks job status every 30 seconds until finished
5. if_success_or_fail - Sends alert if job failed

**Triggers:** trigger_event_grid, trigger_tumbling_streaming
