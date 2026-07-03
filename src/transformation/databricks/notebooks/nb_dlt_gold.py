import dlt
from pyspark.sql.functions import sum, count, avg, round

# Gold 1 - Orders Summary (Fact Table)
@dlt.table(
    name="gold_orders_summary",
    comment="All unified orders - fact table"
)
def gold_orders():
    return dlt.read("silver_unified_orders")

# Gold 2 - Revenue by Category
@dlt.table(
    name="gold_revenue_by_category",
    comment="Total revenue grouped by product category"
)
def gold_category():
    return (
        dlt.read("silver_unified_orders")
        .groupBy("category")
        .agg(
            round(sum("amount"), 2).alias("total_revenue"),
            count("*").alias("order_count"),
            round(avg("amount"), 2).alias("avg_order_value")
        )
    )

# Gold 3 - Revenue by Hour
@dlt.table(
    name="gold_revenue_by_hour",
    comment="Revenue grouped by date and hour"
)
def gold_hourly():
    return (
        dlt.read("silver_unified_orders")
        .groupBy("year", "month", "event_date", "hour")
        .agg(
            round(sum("amount"), 2).alias("hourly_revenue"),
            count("*").alias("hourly_orders")
        )
        .orderBy("year", "month", "event_date", "hour")
    )

# Gold 4 - Revenue by Source
@dlt.table(
    name="gold_revenue_by_source",
    comment="Revenue breakdown by data source"
)
def gold_source():
    return (
        dlt.read("silver_unified_orders")
        .groupBy("source")
        .agg(
            round(sum("amount"), 2).alias("total_revenue"),
            count("*").alias("order_count"),
            round(avg("amount"), 2).alias("avg_order_value")
        )
    )
