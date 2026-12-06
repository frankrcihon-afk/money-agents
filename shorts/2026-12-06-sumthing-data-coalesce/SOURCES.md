# SOURCES — 2026-12-06 SumThing Data "COALESCE kills NULLs"

## SQL facts (verified, not invented)
- PostgreSQL 19 docs, §9.19.2 COALESCE: "The COALESCE function returns the
  first of its arguments that is not null. Null is returned only if all
  arguments are null. It is often used to substitute a default value for
  null values when data is retrieved for display."
  https://www.postgresql.org/docs/current/functions-conditional.html
- Arithmetic with NULL yields NULL: standard SQL NULL-propagation behavior
  (any expression with a NULL input evaluates to NULL unless the function
  explicitly handles it); the video states it as "any math with a NULL
  gives you NULL" and demonstrates price + NULL discount → NULL total.

## B-roll clips (all Coverr, free for commercial use under the Coverr License
https://coverr.co/license — 720p, no premium/AI clips)
1. Seg 0 (hook) — "calculating finances close-up"
   https://cdn.coverr.co/videos/coverr-calculating-finances-close-up/720p.mp4
   (search: https://coverr.co/s?q=calculator)
2. Seg 1 — "a girl using a calculator while sitting at her desk"
   https://cdn.coverr.co/videos/coverr-a-girl-using-a-calculator-while-sitting-at-her-desk-553/720p.mp4
   (search: https://coverr.co/s?q=calculator)
3. Seg 2 — "calculating expenses with cash and calculator"
   https://cdn.coverr.co/videos/coverr-calculating-expenses-with-cash-and-calculator/720p.mp4
   (search: https://coverr.co/s?q=calculator)
4. Seg 3 — "a young man showing results in a meeting"
   https://cdn.coverr.co/videos/coverr-a-young-man-showing-results-in-a-meeting-726/720p.mp4
   (search: https://coverr.co/s?q=spreadsheet)
5. Seg 4 — "close up of a man typing on the keyboard"
   https://cdn.coverr.co/videos/coverr-close-up-of-a-man-typing-on-the-keyboard-4926/720p.mp4
   (search: https://coverr.co/s?q=typing%20laptop)
6. Seg 5 — "a casual man typing on a laptop"
   https://cdn.coverr.co/videos/coverr-a-casual-man-typing-on-a-laptop-9754/720p.mp4
   (search: https://coverr.co/s?q=typing%20laptop)
7. Seg 6 (loop + end card) — "a man working on a laptop at the office"
   https://cdn.coverr.co/videos/coverr-a-man-working-on-a-laptop-at-the-office-9085/720p.mp4
   (search: https://coverr.co/s?q=frustrated%20office%20worker)

Note: an eighth clip ("fingers typing on a laptop", coverr-fingers-typing-on-a-laptop-775)
was downloaded and REJECTED at probe check (soft-focus/blurry throughout) and deleted;
it does not appear in the video.
