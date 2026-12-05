-- Row count of every raw table, checked against docs/data_dictionary.md
SELECT 'stores' AS table_name, COUNT(*) AS n FROM sabai_raw.stores UNION ALL
SELECT 'products', COUNT(*) FROM sabai_raw.products UNION ALL
SELECT 'customers', COUNT(*) FROM sabai_raw.customers UNION ALL
SELECT 'transactions', COUNT(*) FROM sabai_raw.transactions UNION ALL
SELECT 'transaction_items', COUNT(*) FROM sabai_raw.transaction_items UNION ALL
SELECT 'campaigns', COUNT(*) FROM sabai_raw.campaigns UNION ALL
SELECT 'coupons', COUNT(*) FROM sabai_raw.coupons UNION ALL
SELECT 'campaign_members', COUNT(*) FROM sabai_raw.campaign_members UNION ALL
SELECT 'coupon_redemptions', COUNT(*) FROM sabai_raw.coupon_redemptions;
