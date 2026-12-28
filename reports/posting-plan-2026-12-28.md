# Posting plan — week of 2026-12-28 (SumThing Data daily grid, all ET)

Built Mon Dec 28, 2026 by `agents/post_scheduler.py` (10 promo-pack posts
queued), then extended to the SCHEDULE.md daily grid and filtered by the
skip rules. Frank's Dec 3 rule: automatic posting, no per-week approval
gate; veto from the chat delivery.

## Gate checks (Dec 28)
- **Gumroad: still unpublished.** Store https://frankrcihon.gumroad.com
  checked live Dec 28 — "SumThing Data" page with tagline and email
  subscribe box, no products listed, no prices or buy buttons. All 20
  listings remain drafts (payout method + risk review are Frank's steps,
  Dec 4 record). => Every promo-pack post (price + [STORE LINK]) SKIPPED.
  LinkedIn slots converted to value-only tips: no product, no price,
  no store link.
- **LinkedIn:** SumThing Data page live; last week's six tips posted
  Dec 22-27 as the company page. SCHEDULED Tue-Sun 8:00 AM. Mon 8 AM
  slot had passed before this 8:12 AM run — flagged missed.
- **Facebook:** SKIPPED — SumThing Data account disabled (Meta final
  decision Dec 3); Coupler Page deactivated, Frank's call.
- **X:** SKIPPED — 403 / no usable signed-in account (confirmed again in
  the Dec 27 Sunday iteration review).
- **Instagram:** SKIPPED — @sumthingdata suspended (selfie = Frank's
  step); parked, not retried.
- **Reddit:** SKIPPED — u/frankcihon permanently banned from r/excel,
  promo posts spam-removed, packs end in unpublished-product mention.
- **TikTok:** SKIPPED — logged out, Frank-only sign-in; parked.
- **Shorts (noon + 6 PM):** COVERED/exceeded by shorts-every-3-hours
  (8 channels) — no duplicate jobs here.

## Day-by-day grid
| Day | 8 AM LinkedIn | 9 AM FB | Noon X/Short#1 | 5 PM Reddit | 6 PM Short#2 | 7 PM IG/FB |
|---|---|---|---|---|---|---|
| Mon Dec 28 | MISSED (passed) | Skip | Skip X; Short covered | Skip | Covered | Skip |
| Tue Dec 29 | **SCHEDULED: Excel COUNTIFS/SUMIFS tip** | Skip | Skip X; covered | Skip | Covered | Skip |
| Wed Dec 30 | **SCHEDULED: SQL LEFT JOIN anti-join tip** | Skip | Skip X; covered | Skip | Covered | Skip |
| Thu Dec 31 | **SCHEDULED: pandas groupby tip** | Skip | Skip X; covered | Skip | Covered | Skip |
| Fri Jan 1 | **SCHEDULED: one source of truth tip** | Skip | Skip X; covered | Skip | Covered | Skip |
| Sat Jan 2 | **SCHEDULED: GitHub portfolio README tip** | Skip | Skip X; covered | Skip | Covered | Skip |
| Sun Jan 3 | **SCHEDULED: data-cleaning checklist tip** | Skip | Skip X; covered | Skip | Covered | Skip |

Jobs: runonce `sumthing-linkedin-2026-12-29` … `sumthing-linkedin-2027-01-03`,
8:00 AM ET, owner goal:10-000-a-week-income. Each posts exact copy below to
https://www.linkedin.com/company/sumthingdata/ , duplicate-checks first,
reports post link. Sunday iteration = separate sunday-iteration-review job.

## Scheduled LinkedIn copy (exact)

### Tue Dec 29 — Excel COUNTIFS/SUMIFS
Still building helper columns just to count things that meet two conditions? Excel already does that in one formula:

COUNTIFS and SUMIFS.

• =COUNTIFS(region_range, "East", status_range, "Paid") — counts only rows matching BOTH.
• =SUMIFS(amount_range, region_range, "East", status_range, "Paid") — same idea, but adds up the amounts. Note the sum range comes FIRST in SUMIFS.
• Criteria can be comparisons too: ">=1000", "<"&TODAY(), "<>" for non-blank.

No helper columns, no pivot refresh, and the number updates the second your data does.

Which report do you rebuild by hand every week that this would replace?

#Excel #DataAnalytics #DataAnalyst #Spreadsheets

### Wed Dec 30 — SQL LEFT JOIN anti-join
"Which customers have never ordered?" is an interview classic — and a real business question. The pattern is a LEFT JOIN with an IS NULL filter:

SELECT c.customer_id, c.name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL

• LEFT JOIN keeps every customer, matched or not.
• Unmatched customers get NULLs in every orders column.
• Filtering WHERE o.order_id IS NULL leaves exactly the never-ordered list.

Same trick finds products never sold, users never activated, invoices never paid. Any "who's missing?" question is this shape.

What's the "who's missing?" question in your data?

#SQL #DataAnalytics #DataAnalyst #InterviewPrep

### Thu Dec 31 — pandas groupby
The pandas move that replaces an hour of spreadsheet pivoting:

df.groupby("region").agg(
    revenue=("amount", "sum"),
    orders=("order_id", "nunique"),
    avg_order=("amount", "mean"),
)

• groupby splits your data into one bucket per region.
• agg runs a different calculation per column — sum, count of unique orders, average — in a single pass.
• Named aggregation (revenue=, orders=) means your output columns come out already labeled, no renaming cleanup after.

One block of code, a summary table you can sort, chart, or export. And when next month's file lands, you rerun it instead of rebuilding it.

Excel pivot or pandas groupby — which one do you reach for first?

#Python #Pandas #DataAnalytics #DataAnalyst

### Fri Jan 1 — One source of truth
New year, same spreadsheet chaos? The single highest-leverage data habit for a small team isn't a new tool. It's this:

One source of truth.

• Pick ONE file (or table) that holds the official numbers. Everything else links to it — nothing gets retyped.
• Name one owner who updates it, on a set schedule. "Everyone updates it" means no one does.
• Keep a tiny changelog tab: date, what changed, who changed it. Future-you will thank present-you.
• When two numbers disagree, the source of truth wins by default — then you investigate the other one.

Most "our data is a mess" problems are really "we have five versions of the truth" problems.

How many versions of the same number are floating around your team right now?

#SmallBusiness #DataAnalytics #BusinessTips #DataLiteracy

### Sat Jan 2 — GitHub portfolio README
Recruiters spend under a minute on your GitHub profile. Make that minute count:

1. Pin your 3 best projects — not your 3 newest. Best means: real data, a clear question, a finding worth reading.
2. Every pinned repo needs a README with four things: the question you answered, the data you used, one screenshot or chart of the result, and how to run it.
3. Lead with the finding, not the tools. "Found the 3 factors driving 80% of churn" beats "Used Python, pandas, and scikit-learn."
4. Delete or archive the half-finished tutorial clones. They dilute the good work.

Your GitHub isn't a code dump. It's a portfolio that happens to contain code.

What does your pinned section say about you right now?

#GitHub #DataAnalyst #JobSearch #CareerTips

### Sun Jan 3 — Data-cleaning checklist
Before any analysis, run this 5-minute cleaning checklist. It catches the errors that quietly ruin results:

1. Extra spaces: "New York" and "New York " are different values to a computer. TRIM fixes it.
2. Duplicates: same row pasted twice doubles your totals. Check before you sum anything.
3. Mixed date formats: 01/02/2026 is January 2nd or February 1st depending on who typed it. Standardize to YYYY-MM-DD.
4. Blank vs zero: a blank means "unknown," a zero means "none." Averaging them together lies to you.
5. Inconsistent labels: "NY," "N.Y.," and "New York" split one category into three.

Clean data isn't glamorous. It's just the difference between an answer and a guess.

Which of these five has burned you before?

#DataAnalytics #DataCleaning #Excel #DataAnalyst
