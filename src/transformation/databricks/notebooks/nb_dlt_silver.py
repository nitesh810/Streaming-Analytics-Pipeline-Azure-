import dlt
from pyspark.sql.functions import (
    col, current_timestamp, to_date,
    year, month, hour, lit
)

@dlt.expect_or_drop("valid_order_id", "order_id IS NOT NULL")
@dlt.expect_or_drop("valid_amount", "amount > 0")
@dlt.table(
    name="silver_unified_orders",
    comment="Cleaned and unified orders from all 3 sources"
)
def silver_unified():

    # Standardize MySQL
    mysql = (dlt.read("bronze_mysql_orders")
        .select(
            col("order_id").cast("string"),
            col("customer_name"),
            col("product_name").alias("product"),
            col("category"),
            col("amount").cast("double"),
            col("status"),
            col("order_date").cast("timestamp").alias("event_time"),
            col("source")
        )
    )

    # Standardize API
    api = (dlt.read("bronze_api_products")
        .select(
            col("id").cast("string").alias("order_id"),
            lit("API Customer").alias("customer_name"),
            col("title").alias("product"),
            col("category"),
            col("price").cast("double").alias("amount"),
            lit("available").alias("status"),
            col("_load_time").alias("event_time"),
            col("source")
        )
    )

    # Standardize Files
    files = (dlt.read("bronze_files_sales")
        .select(
            col("order_id").cast("string"),
            col("customer_name"),
            col("product"),
            col("category"),
            col("amount").cast("double"),
            col("status"),
            col("order_date").cast("timestamp").alias("event_time"),
            col("source")
        )
    )

    # Combine all 3 sources
    return (mysql
        .unionByName(api, allowMissingColumns=True)
        .unionByName(files, allowMissingColumns=True)
        .dropDuplicates(["order_id", "source"])
        .withColumn("event_date", to_date("event_time"))
        .withColumn("year", year("event_time"))
        .withColumn("month", month("event_time"))
        .withColumn("hour", hour("event_time"))
        .withColumn("ingestion_ts", current_timestamp())
    )
