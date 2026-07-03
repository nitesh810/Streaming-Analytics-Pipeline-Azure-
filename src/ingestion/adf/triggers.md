# ADF Triggers

## trigger_event_grid
Fires instantly when a new file lands in the landing container.
**Type:** Storage event
**Watches:** landing/*.parquet
**Pipeline:** pl_master_orchestrator

## trigger_tumbling_streaming
Runs on a fixed schedule as backup in case Event Grid misses a file.
**Type:** Tumbling window
**Frequency:** Every 5 minutes
**Pipeline:** pl_master_orchestrator
