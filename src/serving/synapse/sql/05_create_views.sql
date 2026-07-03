-- View 1: Orders Summary
CREATE VIEW vw_orders_summary AS
SELECT * FROM OPENROWSET(
    BULK 'orders_summary/',
    DATA_SOURCE = 'gold_streaming_storage',
    FORMAT = 'DELTA'
) AS [result];

-- View 2: Revenue by Category
CREATE VIEW vw_revenue_by_category AS
SELECT * FROM OPENROWSET(
    BULK 'revenue_by_category/',
    DATA_SOURCE = 'gold_streaming_storage',
    FORMAT = 'DELTA'
) AS [result];

-- View 3: Revenue by Hour
CREATE VIEW vw_revenue_by_hour AS
SELECT * FROM OPENROWSET(
    BULK 'revenue_by_hour/',
    DATA_SOURCE = 'gold_streaming_storage',
    FORMAT = 'DELTA'
) AS [result];

-- View 4: Revenue by Source
CREATE VIEW vw_revenue_by_source AS
SELECT * FROM OPENROWSET(
    BULK 'revenue_by_source/',
    DATA_SOURCE = 'gold_streaming_storage',
    FORMAT = 'DELTA'
) AS [result];
