# Sources — SumThing Data long-form (Dec 12, 2026): one-page KPI dashboard

## Footage
- Segments 0–8 (except one sub-clip): screen renders of a synthetic demo
  workbook generated for this video (`demo_kpi_dashboard.xlsx`, generator
  `gen_stages.py`): 240 fictional sales rows, Jan–Dec 2026, 4 regions
  (North/South/East/West), 3 products (Widgets/Gadgets/Services). Stage
  renders (raw data → dashboard skeleton → KPI formulas → region formulas →
  conditional-formatting data bars → chart/sparklines → month dropdown →
  finished dashboard) were rendered from the actual computed values and
  turned into slow-scroll screen clips (`clip_stage1_raw` …
  `clip_stage8_final` in `clips/`). Every number spoken matches the
  generated file (see `demo_stats.json`): Dec 2026 revenue $66,796.47,
  420 orders, 20 transactions, $159.04 avg/order, East top region at
  $35,370.35 (53.0% of December), December the tallest monthly bar.
- One sub-clip (Step 1): Coverr stock — typing on a laptop keyboard
  https://cdn.coverr.co/videos/coverr-typing-on-a-laptop-keyboard-8013/1080p.mp4
  (Coverr License, free for commercial use; no premium/AI clips used).
- Thumbnail D reuses the fleet's generic illustrated shocked-face asset
  (`shorts/thumbs/media-generation-shocked-face-generic-*.png`).

## Facts / formulas
No external statistics are claimed; all data is fictional demo data.
Excel formulas taught (all present verbatim in `demo_kpi_dashboard.xlsx`):
- Total Revenue: `=SUMIFS(Sales!$E:$E,Sales!$A:$A,">="&$B$2,Sales!$A:$A,"<"&EDATE($B$2,1))`
- Total Orders: same SUMIFS over `Sales!$D:$D`
- Transactions: `=COUNTIFS(Sales!$A:$A,">="&$B$2,Sales!$A:$A,"<"&EDATE($B$2,1))`
- Avg / Order: `=IF(B6=0,0,B5/B6)`; Avg Transaction: `AVERAGEIFS` over Revenue
- Region revenue: SUMIFS with extra `Sales!$B:$B,$A12` criterion
- Best region: `=MAX($B$12:$B$15)`;
  Top region name: `=INDEX($A$12:$A$15,MATCH(MAX($B$12:$B$15),$B$12:$B$15,0))`
- Conditional formatting data bars (Home → Conditional Formatting → Data Bars),
  monthly helper table + Insert → Column Chart, Insert → Sparklines → Line,
  month dropdown via Data → Data Validation → List (`=$H$3:$S$3`, first-of-month dates).
