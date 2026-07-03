# ADF Datasets

## ds_mysql_orders
Points to the orders table in MySQL.
**Linked Service:** ls_mysql_streaming

## ds_mysql_watermark
Points to the watermark_table in MySQL.
**Linked Service:** ls_mysql_streaming

## ds_adls_mysql_landing
Parquet file destination for MySQL data.
**Path:** landing/mysql/orders/
**Linked Service:** ls_adls_streaming

## ds_adls_api_landing
JSON file destination for API data.
**Path:** landing/api/products/
**Linked Service:** ls_adls_streaming

## ds_adls_files_landing
CSV file destination for partner files.
**Path:** landing/files/
**Linked Service:** ls_adls_streaming

## ds_http_fakestore_products
Points to the Fake Store API products endpoint.
**Relative URL:** /products
**Linked Service:** ls_fakestore_api
