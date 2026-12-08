-- Part A: does every table have one row per primary key?
SELECT 'stores' AS table_name, COUNT(*) AS n_rows, COUNT(DISTINCT store_id) AS n_keys FROM sabai_raw.stores
UNION ALL
SELECT 'products', COUNT(*), COUNT(DISTINCT product_id) FROM sabai_raw.products
UNION ALL
SELECT 'customers', COUNT(*), COUNT(DISTINCT customer_id) FROM sabai_raw.customers
UNION ALL
SELECT 'transactions', COUNT(*), COUNT(DISTINCT transaction_id) FROM sabai_raw.transactions
UNION ALL
SELECT 'transaction_items', COUNT(*),
       COUNT(DISTINCT CONCAT(CAST(transaction_id AS STRING), '-', CAST(line_no AS STRING)))
FROM sabai_raw.transaction_items
UNION ALL
SELECT 'campaigns', COUNT(*), COUNT(DISTINCT campaign_id) FROM sabai_raw.campaigns
UNION ALL
SELECT 'coupons', COUNT(*), COUNT(DISTINCT coupon_id) FROM sabai_raw.coupons
UNION ALL
SELECT 'campaign_members', COUNT(*), COUNT(DISTINCT CONCAT(campaign_id, '-', customer_id)) FROM sabai_raw.campaign_members
UNION ALL
SELECT 'coupon_redemptions', COUNT(*), COUNT(DISTINCT redemption_id) FROM sabai_raw.coupon_redemptions;

-- Part B: how many rows in transaction_items are exact copies?
SELECT
  (SELECT COUNT(*) FROM sabai_raw.transaction_items) AS n_rows,
  (SELECT COUNT(*) FROM (SELECT DISTINCT * FROM sabai_raw.transaction_items)) AS n_distinct_rows,
  (SELECT COUNT(*) FROM sabai_raw.transaction_items)
    - (SELECT COUNT(*) FROM (SELECT DISTINCT * FROM sabai_raw.transaction_items)) AS n_extra_rows;

-- How many receipts contain duplicate rows?
WITH dup_rows AS (
  SELECT transaction_id
  FROM sabai_raw.transaction_items
  WHERE TRUE
  QUALIFY COUNT(*) OVER (PARTITION BY transaction_id, line_no) > 1
)
SELECT COUNT(DISTINCT transaction_id) AS n_receipts_affected
FROM dup_rows;
