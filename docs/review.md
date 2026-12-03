# Review

**What I tested:** the model's cleaning and categorising advice for a messy order file, checked against doing it myself in code.

**My own run (docs/sheet-tools/report.txt)**
- 198 raw rows, 8 duplicate order IDs removed, so 190 clean orders.
- 12 different product spellings became 8 products. Dates came in three formats and all parsed (Mar 1 to May 27).
- Sales rose 64% from March to May, and Gift boxes were the biggest category every month.
- Adding the June batch worked, but "iced peach" (a new product) landed in "Unsorted". A fixed rule can't know new products, and that's exactly what a refresh needs to catch.

**Where the model's advice was wrong**
- Its date fix `DATE(LEFT(A2,3), RIGHT(A2,3), 1)` would fail: "Mar" isn't a year, and the day is thrown away.
- Its duplicate check counted the product column, not order_id.
- The category formula uses `SEARCH(...) > 0`, which errors (#VALUE!) when the word isn't found, so the nested IF breaks on most rows. It also put Jasmine Pearls under Herbal and Peppermint under Black.
- The June steps mention an `APPEND` function and a "Refresh All" button that Sheets doesn't have.

**What was fine:** the three chart ideas and the summary wording.

**Verdict:** partial. The model is OK for ideas, but every formula needs testing on real rows.
