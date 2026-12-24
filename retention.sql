-- SQLite | Illustrative orders, January and February 2026
-- A customer counts only once per calendar month.
WITH orders(customer, ordered_at) AS (
  VALUES ('A','2026-01-02'), ('B','2026-01-05'), ('C','2026-01-08'),
         ('D','2026-01-09'), ('A','2026-02-01'), ('A','2026-02-09'),
         ('C','2026-02-12'), ('E','2026-02-13'), ('F','2026-02-20')
),
activity AS (
  SELECT DISTINCT customer, substr(ordered_at,1,7) AS month
  FROM orders
)
SELECT count(*) AS january_customers,
       count(f.customer) AS retained,
       round(100.0 * count(f.customer) / nullif(count(*),0),1) AS retention_pct
FROM activity j
LEFT JOIN activity f ON f.customer = j.customer AND f.month = '2026-02'
WHERE j.month = '2026-01';
