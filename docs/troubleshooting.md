# Troubleshooting

## Issue: DLT pipeline fails with PERMISSION_DENIED
**Cause:** Storage credential does not have access to ADLS container.

**Fix:** Go to storage account Access Control (IAM) and add role "Storage Blob Data Contributor" to the Databricks access connector.

## Issue: External location Path Exists check fails
**Cause:** Container is empty (no files yet).

**Fix:** This is not critical. Ignore if Read, Write, List, Delete checks pass.

## Issue: Cannot specify explicit path for table in Unity Catalog
**Cause:** Unity Catalog manages table storage internally.

**Fix:** Remove the `path` parameter from `@dlt.table()`. Use export notebook to copy data to ADLS separately.

## Issue: bronze_mysql_orders shows 0 records
**Cause:** Watermark already updated to current time, no new rows found.

**Fix:** Insert new rows in MySQL or reset watermark table to an earlier date.

## Issue: ADF Web Activity returns 404 Not Found
**Cause:** Wrong Databricks API URL.

**Fix:** Use exact format: https://<workspace-url>/api/2.1/jobs/run-now

## Issue: Until activity expression error - result_state not found
**Cause:** `result_state` is only available after job is fully terminated.

**Fix:** Use `life_cycle_state` to check if job is TERMINATED, then check `result_state` separately in If Condition.

## Issue: SHIR shows Unavailable
**Cause:** Integration Runtime service stopped on local machine.

**Fix:** Open Integration Runtime Configuration Manager, click Start Service, register with correct Key1 from ADF portal.

## Issue: Key Vault linked service test fails with DNS error
**Cause:** Using Self-Hosted IR instead of Azure IR for cloud resource.

**Fix:** Change Connect via Integration Runtime to AutoResolveIntegrationRuntime.
