# Power BI Dashboard

## File
streaming_analytics_dashboard.pbix

## Connection
This dashboard connects to Azure Synapse Serverless SQL using DirectQuery mode.

**Server:** synw-streaming-pd-ondemand.sql.azuresynapse.net
**Database:** streaming_gold
**Authentication:** SQL login

## Data Source
The dashboard uses 4 views:
- vw_orders_summary
- vw_revenue_by_category
- vw_revenue_by_hour
- vw_revenue_by_source

## Visuals
| Visual | Type | Data |
|--------|------|------|
| Total Orders | Card | Count of order_id |
| Total Revenue | Card | Sum of amount |
| Active Sources | Card | Count distinct source |
| Revenue by Category | Bar Chart | category vs total_revenue |
| Revenue by Source | Donut Chart | source vs total_revenue |
| Revenue Trend | Line Chart | event_date vs hourly_revenue |
| Top Orders | Table | Order details |

## Refresh
Since the dashboard uses DirectQuery, it always shows the latest data from Synapse without needing manual refresh.
