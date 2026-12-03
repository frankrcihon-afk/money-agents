#!/usr/bin/env python3
"""Product Studio Agent — builds sellable digital products from templates.
Outputs land in products/, ready for Frank to list on Gumroad/Etsy (his
accounts, his prices). Products here are generic — no personal data.
Usage: python3 product_studio.py"""
import os
os.makedirs("products", exist_ok=True)

RESUME = """# ATS Data Analyst Resume Template (fill-in)
FIRST NAME LAST NAME
City, ST | email@example.com | phone | LinkedIn URL

## SUMMARY
Data analyst with [X] projects in Python, SQL, and Excel. [One line: strongest result, e.g. "Built a churn model reaching 80.6% accuracy on 7,000+ customer records."]

## SKILLS
Python (pandas, matplotlib) | SQL (SELECT, joins, filtering) | Excel (PivotTables, Power Query) | Statistical analysis | Machine learning fundamentals | Git/GitHub

## PROJECTS
**Project Name** — tools used
- What you analyzed, how big the data was, and the measurable result.

## EXPERIENCE
**Role — Organization** (Mon YYYY - Mon YYYY)
- Action verb + task + result.

## EDUCATION
Degree, School, Graduation date, GPA if 3.5+

## CERTIFICATIONS
Name, year.
"""

SQL_GUIDE = """# SQL for Data Analysts — Interview Cheat Sheet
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
"""

TRACKER = """company,role,req_id,status,date_applied,confirmation,notes
Example Corp,Data Analyst Intern,12345,submitted,2026-12-01,IJA-ABC123,Assessment due Dec 12
"""

open("products/ats-resume-template.md", "w").write(RESUME)
open("products/sql-cheat-sheet.md", "w").write(SQL_GUIDE)
open("products/internship-tracker.csv", "w").write(TRACKER)
print("products written: ats-resume-template.md, sql-cheat-sheet.md, internship-tracker.csv")
