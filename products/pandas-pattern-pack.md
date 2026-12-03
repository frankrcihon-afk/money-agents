# Python (pandas) for Data Analysis — Pattern Pack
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
