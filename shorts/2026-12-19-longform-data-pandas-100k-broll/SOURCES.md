# Sources — SumThing Data long-form (Dec 19, 2026): pandas workflow end-to-end

## Footage
- All segments: screen renders of a real pandas workflow generated for this
  video (`gen_stages.py`). A synthetic messy CSV was generated and actually
  cleaned/grouped/charted with pandas; stage renders (raw mess → read_csv →
  drop_duplicates → type fixes/blanks → groupby → monthly chart → export →
  finished result) show the real code and computed values, turned into
  slow-scroll screen clips (`clip_stage1_raw` … `clip_stage8_final` in
  `clips/`). No stock footage.
- Thumbnail D reuses the fleet's generic illustrated shocked-face asset
  (`shorts/thumbs/media-generation-shocked-face-generic-*.png`).

## Data (fictional demo data — every spoken number matches `demo_stats.json`)
- `demo_messy_100k.csv`: exactly 100,000 rows generated for this video
  (96,000 unique fictional orders, Jan–Dec 2026, 4 regions, 3 products,
  plus 4,000 exact duplicate rows; mixed date formats, region case/spacing
  variants, revenue as text with $/commas, 1,800 blank revenues and
  900 blank regions injected before duplication).
- Workflow run for real in `gen_stages.py`:
  `pd.read_csv(..., dtype=str, keep_default_na=False)` → shape (100000, 6);
  `drop_duplicates()` removed 4,000 → 96,000 rows;
  `pd.to_numeric` after stripping `[$,]` (errors="coerce"),
  `pd.to_datetime(format="mixed")`, region strip/title,
  drop blank revenue/region → 93,316 clean orders
  (blank counts overlap slightly, hence 96,000 − 2,684 = 93,316);
  `groupby("region")["revenue"].agg(["sum","count"])` →
  total revenue $191,574,597.21, avg order $2,052.97,
  East top region $61,294,186.42 (32.0%), then South $45,911,054.78,
  West $42,298,447.32, North $42,070,908.69;
  monthly groupby → December 2026 peak $23,162,189.09
  (January $12,252,462.04, so December is nearly double January);
  top product Services $99,280,792.13 (shown in stats, not narrated).
- Outputs saved: `demo_clean.csv` (93,316 rows),
  `demo_region_summary.csv`, `demo_stats.json`.
- No external statistics are claimed; all data is fictional demo data.
