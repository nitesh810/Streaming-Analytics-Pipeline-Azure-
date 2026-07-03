import dlt
from pyspark.sql.functions import current_timestamp, lit

# Bronze 1 - MySQL Source
@dlt.table(
    name="bronze_mysql_orders",
    comment="Raw orders from MySQL via ADF incremental load"
)
def bronze_mysql():
    return (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "parquet")
        .option("cloudFiles.schemaLocation",
                "abfss://checkpoints@ststreamingpd.dfs.core.windows.net/bronze_schema/mysql")
        .load("abfss://landing@ststreamingpd.dfs.core.windows.net/mysql/orders/")
        .withColumn("source", lit("mysql"))
        .withColumn("_load_time", current_timestamp())
    )

# Bronze 2 - API Source
@dlt.table(
    name="bronze_api_products",
    comment="Raw products from Fake Store API"
)
def bronze_api():
    return (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "json")
        .option("cloudFiles.inferColumnTypes", "true")
        .option("cloudFiles.schemaLocation",
                "abfss://checkpoints@ststreamingpd.dfs.core.windows.net/bronze_schema/api")
        .load("abfss://landing@ststreamingpd.dfs.core.windows.net/api/products/")
        .withColumn("source", lit("api"))
        .withColumn("_load_time", current_timestamp())
    )

# Bronze 3 - Files Source
@dlt.table(
    name="bronze_files_sales",
    comment="Raw sales from partner CSV files"
)
def bronze_files():
    return (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "csv")
        .option("header", "true")
        .option("cloudFiles.inferColumnTypes", "true")
        .option("cloudFiles.schemaLocation",
                "abfss://checkpoints@ststreamingpd.dfs.core.windows.net/bronze_schema/files")
        .load("abfss://landing@ststreamingpd.dfs.core.windows.net/files/")
        .withColumn("source", lit("files"))
        .withColumn("_load_time", current_timestamp())
    )
    