# Data Dictionary

## Bronze Tables

### bronze_mysql_orders
| Column | Type | Description |
|--------|------|-------------|
| order_id | string | Order ID from MySQL |
| customer_name | string | Customer name |
| product_name | string | Product name |
| category | string | Product category |
| amount | double | Order amount |
| status | string | Order status |
| source | string | Always "mysql" |

### bronze_api_products
| Column | Type | Description |
|--------|------|-------------|
| id | integer | Product ID from API |
| title | string | Product title |
| price | double | Product price |
| category | string | Product category |
| source | string | Always "api" |

### bronze_files_sales
| Column | Type | Description |
|--------|------|-------------|
| order_id | string | Order ID from file |
| customer_name | string | Customer name |
| product | string | Product name |
| category | string | Category |
| amount | double | Amount |
| source | string | Always "files" |

## Silver Table

### silver_unified_orders
| Column | Type | Description |
|--------|------|-------------|
| order_id | string | Unified order ID |
| customer_name | string | Customer name |
| product | string | Product name |
| category | string | Category |
| amount | double | Amount |
| event_time | timestamp | When order happened |
| event_date | date | Date only |
| year | integer | Year |
| month | integer | Month |
| hour | integer | Hour |
| source | string | mysql, api, or files |

## Gold Tables

### gold_orders_summary
Same columns as silver_unified_orders. All orders in one place.

### gold_revenue_by_category
| Column | Type | Description |
|--------|------|-------------|
| category | string | Product category |
| total_revenue | double | Sum of all sales |
| order_count | long | Number of orders |
| avg_order_value | double | Average order size |

### gold_revenue_by_hour
| Column | Type | Description |
|--------|------|-------------|
| year | integer | Year |
| month | integer | Month |
| event_date | date | Date |
| hour | integer | Hour of day |
| hourly_revenue | double | Revenue that hour |
| hourly_orders | long | Orders that hour |

### gold_revenue_by_source
| Column | Type | Description |
|--------|------|-------------|
| source | string | mysql, api, or files |
| total_revenue | double | Sum of revenue |
| order_count | long | Number of orders |
| avg_order_value | double | Average order size |

