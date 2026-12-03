# SQL for Data Analysts — Interview Cheat Sheet
## The 12 patterns that cover 90% of analyst interviews
1. SELECT + WHERE — filter rows: SELECT * FROM orders WHERE total > 100;
2. GROUP BY + aggregates — revenue by month: SELECT month, SUM(total) FROM orders GROUP BY month;
3. ORDER BY + LIMIT — top 10 customers by spend.
4. INNER JOIN — combine tables on a key.
5. LEFT JOIN — keep all rows from the left table (find customers with NO orders: WHERE right.id IS NULL).
6. CASE WHEN — bucket values into labels.
7. Subqueries — filter by an aggregate (above-average orders).
8. CTEs (WITH) — readable multi-step logic.
9. Window functions — ROW_NUMBER(), RANK(), running SUM() OVER (PARTITION BY ... ORDER BY ...).
10. HAVING vs WHERE — HAVING filters groups, WHERE filters rows.
11. DISTINCT + COUNT(DISTINCT) — unique counts.
12. Date functions — month extraction, DATEDIFF, rolling windows.
## Practice set: 10 questions with worked answers inside the full edition.
