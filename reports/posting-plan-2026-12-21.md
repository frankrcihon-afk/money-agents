# Posting plan — week of 2026-12-21 (SumThing Data daily grid, all ET)

Built Mon Dec 21, 2026 by `agents/post_scheduler.py` (10 promo-pack posts
queued), then extended to the SCHEDULE.md daily grid and filtered by the
skip rules. Frank's Dec 3 rule: automatic posting, no per-week approval
gate; veto from the chat delivery.

## Gate checks (Dec 21)
- **Gumroad: still unpublished.** Public store https://frankrcihon.gumroad.com
  checked Dec 21 — no products listed. All 20 listings remain drafts
  (payout method + risk review are Frank's steps, Dec 4 record).
  => Every promo-pack post (price + [STORE LINK]) SKIPPED. LinkedIn slots
  converted to value-only tips: no product, no price, no store link.
- **LinkedIn:** SumThing Data page live (1 follower, signed in Dec 20,
  last post Dec 3 launch). SCHEDULED Tue–Sun 8:00 AM. Mon 8 AM slot had
  passed before this 8:12 AM run — flagged missed.
- **Facebook:** SKIPPED — no SumThing Data Page from the disabled account
  (Meta final decision Dec 3); Coupler Page deactivated Dec 14, Frank's call.
- **X:** SKIPPED — 403 / no usable signed-in account (Dec 13–20).
- **Instagram:** SKIPPED — @sumthingdata suspended (selfie = Frank's step);
  @couplerandcockpit logged out / reCAPTCHA-blocked.
- **Reddit:** SKIPPED — u/frankcihon permanently banned from r/excel
  (Dec 3 Rule 10, appeal = Frank's decision), first promo posts spam-removed,
  packs end in unpublished-product mention. Comment-first warm-up only.
- **TikTok:** SKIPPED — logged out / profile not found, Frank-only sign-in.
- **Shorts (noon + 6 PM):** COVERED/exceeded by shorts-every-3-hours
  (8 channels) — no duplicate jobs here.

## Day-by-day grid
| Day | 8 AM LinkedIn | 9 AM FB | Noon X/Short#1 | 5 PM Reddit | 6 PM Short#2 | 7 PM IG/FB |
|---|---|---|---|---|---|---|
| Mon Dec 21 | MISSED (passed) | Skip | Skip X; Short covered | Skip | Covered | Skip |
| Tue Dec 22 | **SCHEDULED: Excel XLOOKUP tip** | Skip | Skip X; covered | Skip | Covered | Skip |
| Wed Dec 23 | **SCHEDULED: SQL ROW_NUMBER tip** | Skip | Skip X; covered | Skip | Covered | Skip |
| Thu Dec 24 | **SCHEDULED: Power Query unpivot tip** | Skip | Skip X; covered | Skip | Covered | Skip |
| Fri Dec 25 | **SCHEDULED: mean vs median tip** | Skip | Skip X; covered | Skip | Covered | Skip |
| Sat Dec 26 | **SCHEDULED: ATS resume bullets tip** | Skip | Skip X; covered | Skip | Covered | Skip |
| Sun Dec 27 | **SCHEDULED: 5 weekly business numbers tip** | Skip | Skip X; covered | Skip | Covered | Skip |

Jobs: runonce `sumthing-linkedin-2026-12-22` … `-12-27`, 8:00 AM ET,
owner goal:10-000-a-week-income. Each posts exact copy below to
https://www.linkedin.com/company/sumthingdata/ , duplicate-checks first,
reports post link. Sunday iteration = separate sunday-iteration-review job.

## Scheduled LinkedIn copy (exact)

### Tue Dec 22 — Excel XLOOKUP
Stop Googling the same Excel formula syntax every week. Start with the one that replaces three:

XLOOKUP does what VLOOKUP, INDEX/MATCH, and IFERROR used to do together:
• =XLOOKUP(lookup_value, lookup_array, return_array, "Not found") — the 4th argument is your built-in error message.
• It searches in any direction, so your lookup column no longer has to be first.
• Add match_mode -1 for "exact match or next smaller" — perfect for price tiers and grade bands.

One formula, fewer broken spreadsheets.

Which formula do you still Google every single time?

#Excel #DataAnalytics #DataAnalyst #Spreadsheets

### Wed Dec 23 — SQL ROW_NUMBER dedup
Blanking on window functions mid-interview? This is the one pattern to lock in:

ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC)

• PARTITION BY = restart the count for each customer.
• ORDER BY ... DESC = newest row gets number 1.
• Wrap it in a CTE and filter WHERE rn = 1 — now you have each customer's latest order, no duplicates.

That single pattern answers "latest per group," "top 3 per category," and half of all dedup questions.

What's the SQL question that trips you up most?

#SQL #DataAnalytics #DataAnalyst #InterviewPrep

### Thu Dec 24 — Power Query unpivot
Manual copy-paste cleaning eating hours every week? The fix is one Power Query button most people never click:

Unpivot Columns.

When your data arrives wide — Jan, Feb, Mar as separate columns — select those month columns, right-click, Unpivot. Power Query turns them into two tidy columns: Month and Value.

• Now PivotTables, charts, and filters all work the way they should.
• Next month's file? Drop it in and hit Refresh. The cleanup replays itself.

Wide data is for reading. Long data is for analyzing.

What's the messiest spreadsheet format you get handed?

#Excel #PowerQuery #DataAnalytics #DataAnalyst

### Fri Dec 25 — Mean vs median
Your "average" is lying to you — politely, and with decimals.

One $10,000 order in a list of $50 orders drags the mean wherever it wants. The median just shrugs: half your orders are above it, half below.

Rule of thumb:
• Salaries, house prices, order values, response times → report the median.
• Totals that must add up (revenue, hours, units) → the mean earns its keep.
• When mean and median disagree wildly, that gap IS the story. Go find the outliers.

Which number does your team report — and is it the honest one?

#Statistics #DataAnalytics #DataAnalyst #DataLiteracy

### Sat Dec 26 — ATS resume bullets
Resumes get rejected by software before a human ever sees them. Three fixes that take 20 minutes:

1. Mirror the job post's exact skill words — if it says "SQL," your resume should say "SQL," not "database querying."
2. Quantify every bullet: "Cleaned 40,000-row sales file, cut weekly report time from 3 hours to 20 minutes" beats "responsible for reports."
3. One column, standard headings (Experience, Skills, Education). Fancy two-column layouts scramble in ATS parsers.

The software isn't judging your talent. It's pattern-matching. Make the pattern easy to find.

What's the weakest bullet on your resume right now?

#ResumeTips #DataAnalyst #JobSearch #CareerTips

### Sun Dec 27 — 5 weekly business numbers
Flying blind on your own sales numbers? You don't need a dashboard department. You need five numbers, every Monday:

1. Revenue this week vs last week
2. Number of orders / customers
3. Average order value (revenue ÷ orders)
4. Your best-selling item — and its share of revenue
5. Repeat customers vs new ones

Five numbers, one spreadsheet, ten minutes. Trends show up in week three. Problems show up before they get expensive.

Which of the five would surprise you most right now?

#SmallBusiness #DataAnalytics #BusinessTips #KPI
