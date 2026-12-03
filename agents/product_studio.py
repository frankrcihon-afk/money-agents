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

# ---- wave 2: five more products (added Dec 3, 2026) ----
PANDAS = """# Python (pandas) for Data Analysis — Pattern Pack
## The 15 patterns behind most analyst work
1. Load + inspect: pd.read_csv(), .head(), .info(), .describe()
2. Clean: .dropna(), .fillna(), .drop_duplicates(), .str.strip()
3. Filter: df[df.col > x], .query(), .isin()
4. Group + aggregate: df.groupby('segment').agg(revenue=('price','sum'), n=('id','count'))
5. Merge: pd.merge(a, b, on='key', how='left') — and how to check row counts after
6. Pivot: df.pivot_table(index=, columns=, values=, aggfunc=)
7. Sort + rank: .sort_values(), .rank(), top-N per group with groupby().head()
8. Dates: pd.to_datetime(), .dt.month, resample('ME')
9. Apply + lambda for row logic; when to vectorize instead
10. Rolling windows: .rolling(7).mean()
11. String work: .str.contains(), .str.extract() with regex
12. Categorical cleanup: .replace(), .map()
13. Export: .to_csv(index=False), .to_excel()
14. Quick charts: .plot(kind='bar'), matplotlib basics
15. Sanity checks: assert row counts, totals, and null rates after every step
Each pattern ships with a worked example on a sample dataset in the full edition.
"""
EXCEL = """# Excel Power Query + PivotTables — Analyst Field Guide
## Power Query (Get & Transform)
- Import from CSV/folder/web; the Applied Steps pane is your audit trail
- Split/merge columns, unpivot (the #1 interview skill), data types, replace errors
- Append vs Merge queries (= SQL UNION vs JOIN)
- Load to Data Model for multi-table pivots
## PivotTables that answer questions
- Rows/Columns/Values/Filters layout; % of total, running totals, difference-from
- Grouping dates by month/quarter; slicers + timelines for dashboards
- Calculated fields and when to use Power Pivot/DAX instead
## 10 practice builds with before/after screenshots in the full edition.
"""
INTERVIEW = """# Data Analyst Interview Prep Pack
## 25 questions with model answers
SQL (8): joins, window functions, dedup, top-N per group, funnel query...
Python/pandas (6): cleaning, groupby, merge pitfalls, a churn walkthrough...
Excel (4): pivot vs formula, Power Query steps, VLOOKUP vs INDEX/MATCH...
Statistics (4): p-values in plain English, A/B test design, correlation traps...
Behavioral (3): STAR stories — a hard dataset, a wrong result you caught, a stakeholder pushback...
Plus: a 7-day study plan and a one-page cheat sheet for the morning of.
"""
FREELANCE = """# Freelance Data Analyst — Starter Kit
## Pricing guide (2026, US remote)
- Data cleaning / one-off analysis: $35–$60/hr or $250–$600 fixed
- Recurring dashboard/report: $500–$1,500 build + $150–$400/mo upkeep
- Rule: price the outcome (hours saved, decisions made), not the keystrokes
## Proposal templates (3)
Short (job boards), warm (referrals), and upsell (past clients) — fill-in versions inside.
## Scope checklist
Data access, deliverable format, revision rounds, deadline, payment terms (50% upfront on fixed work), kill fee.
## First-client playbook: where to find them, what to send, what to never promise.
"""
PORTFOLIO = """# GitHub Portfolio README Templates (3 styles)
## Style A — Analyst: projects table with dataset, tools, result metric, and link per row
## Style B — Storyteller: one hero project, narrative README, charts embedded
## Style C — Minimal: skills matrix + project cards
Each template includes: headline formula, project description formula
("Question → Data → Method → Result"), and a checklist for what recruiters scan in 30 seconds.
Copy-paste Markdown included for all three.
"""
open("products/pandas-pattern-pack.md", "w").write(PANDAS)
open("products/excel-power-query-guide.md", "w").write(EXCEL)
open("products/interview-prep-pack.md", "w").write(INTERVIEW)
open("products/freelance-starter-kit.md", "w").write(FREELANCE)
open("products/github-portfolio-templates.md", "w").write(PORTFOLIO)
print("wave 2 written: pandas-pattern-pack, excel-power-query-guide, interview-prep-pack, freelance-starter-kit, github-portfolio-templates")

# ---- wave 3: five more products (added Dec 3, 2026, at Frank's request) ----
EXCEL_FORMULAS = """# Excel Formulas Field Guide — The 30 Formulas Analysts Actually Use
## Lookup: XLOOKUP, INDEX+MATCH, VLOOKUP (and when each breaks)
## Conditional aggregation: SUMIFS, COUNTIFS, AVERAGEIFS
## Text: TEXTSPLIT, TEXTJOIN, LEFT/RIGHT/MID, TRIM, PROPER
## Dates: EOMONTH, DATEDIF, NETWORKDAYS, YEARFRAC
## Logic: IF, IFS, IFERROR, AND/OR, SWITCH
## Dynamic arrays: FILTER, SORT, UNIQUE, SEQUENCE, LET
Each formula: syntax, a worked example, the common error, and the fix.
Plus a one-page "which formula do I need?" decision chart.
"""
VIZ = """# Data Visualization With Python — matplotlib Starter Pack
## The 6 charts that cover most reporting
Bar, line, scatter, histogram, box plot, heatmap — when each one is honest and when it lies.
## Recipes (copy-paste)
Labeled bars with value annotations; dual-series line charts; scatter with trend line;
distribution histograms; correlation heatmaps; small multiples.
## Styling that looks professional
Titles that state the takeaway, axis labels with units, consistent color, no chartjunk,
exporting at print quality (dpi, tight layout) for reports and slides.
"""
STATS = """# Statistics for Analysts — Plain-English Workbook
## Core ideas, zero jargon walls
Mean vs median and when each misleads; spread (range, IQR, standard deviation);
distributions and outliers; percentiles.
## Inference without tears
Sampling, confidence intervals in plain English, p-values (what they are and are NOT),
correlation vs causation, regression read-outs.
## Worked examples
Churn comparison, A/B test read-out, salary benchmarking — each with the numbers
shown step by step and the sentence you can say to a stakeholder.
"""
CYBER = """# Cybersecurity Basics for Small Business — Owner's Checklist
## The 12 controls that stop most real-world incidents
MFA everywhere, password manager, automatic updates, tested backups (3-2-1),
email phishing basics, least-privilege accounts, device encryption, vendor access review.
## One-page checklists
New employee setup, departing employee offboarding, incident first-hour playbook
(who to call, what to preserve, what NOT to pay or click).
## Written for owners, not IT staff — every item has a "done when" test.
"""
LINKEDIN = """# LinkedIn Profile Optimization for Data Analysts
## The 30-second scan
Headline formulas (role + tools + proof), the About section structure,
featured section: what to pin (portfolio, dashboards, write-ups).
## Experience bullets that quantify
Before/after rewrites: "responsible for reports" -> "cut weekly reporting from 4 hours to 20 minutes".
## Skills + search
The exact skill list recruiters filter on for analyst roles, endorsement strategy,
and a weekly 15-minute visibility routine (posts, comments, connections).
"""
open("products/excel-formulas-guide.md", "w").write(EXCEL_FORMULAS)
open("products/python-viz-pack.md", "w").write(VIZ)
open("products/statistics-workbook.md", "w").write(STATS)
open("products/cyber-small-business.md", "w").write(CYBER)
open("products/linkedin-optimization.md", "w").write(LINKEDIN)
print("wave 3 written: excel-formulas-guide, python-viz-pack, statistics-workbook, cyber-small-business, linkedin-optimization")
