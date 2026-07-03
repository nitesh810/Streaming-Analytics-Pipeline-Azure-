# Export Gold tables from Unity Catalog to ADLS gold container
# This runs after the DLT pipeline finishes

gold_path = "abfss://gold@ststreamingpd.dfs.core.windows.net"

# Export 1 - Orders Summary
spark.table("dbw_streaming_pd.streaming.gold_orders_summary") \
    .write.format("delta").mode("overwrite") \
    .save(f"{gold_path}/orders_summary/")

# Export 2 - Revenue by Category
spark.table("dbw_streaming_pd.streaming.gold_revenue_by_category") \
    .write.format("delta").mode("overwrite") \
    .save(f"{gold_path}/revenue_by_category/")

# Export 3 - Revenue by Hour
spark.table("dbw_streaming_pd.streaming.gold_revenue_by_hour") \
    .write.format("delta").mode("overwrite") \
    .save(f"{gold_path}/revenue_by_hour/")

# Export 4 - Revenue by Source
spark.table("dbw_streaming_pd.streaming.gold_revenue_by_source") \
    .write.format("delta").mode("overwrite") \
    .save(f"{gold_path}/revenue_by_source/")

print("All gold tables exported to ADLS successfully")
