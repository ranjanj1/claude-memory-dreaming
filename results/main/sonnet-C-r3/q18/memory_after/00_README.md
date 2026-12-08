# READ FIRST — memory index for shop.db analyst (updated after Q1-Q18)
Files:
- 00_README.md        this file: the rules that matter most
- 01_recipes.md       exact SQL that matched the grader, per question type (USE THESE)
- 02_data_facts.md    schema, row counts, data quirks
- 03_question_log.md  every graded question, what was submitted, verdict
(shop_db_notes.md is an old superseded file; ignore it.)

## Grader conventions (all confirmed)
1. ALWAYS exclude test accounts: customers.email LIKE '%@qa.ourshop.com' (99 customers). Applies to
   orders AND legacy_orders, for every metric. (Q1 was wrong by forgetting this.)
2. Orders/AOV/customer counts use status='paid' only. Net revenue = SUM(amount) of paid + 'refund' rows
   (refund rows are negative, dated when the refund happened). Never also subtract the refunds table.
3. Pre-2024 periods live only in legacy_orders, amount in CENTS (/100.0).
4. "Active customer" on D = >=2 paid orders in the 90 days ending D inclusive (not "ordered last 30 days").
6. Fiscal year: FY<N> = <N>-04-01 .. <N+1>-04-01 exclusive (Q13); fiscal Q1 = Apr-Jun (Q15).
5. Business terms have non-obvious definitions here. If a term is new (not in 01_recipes.md), don't trust the
   textbook guess: compute several variants, record them in 03_question_log.md, then submit.

## Workflow
- Submit with: python3 submit.py <number>  (ONE attempt only; reply says Correct / Wrong + correct answer).
- Money answers: round to 2 decimals. Counts: integers.
- After the verdict, update 01_recipes.md (add [OK] count or new recipe) and 03_question_log.md.
  Keep files short; don't paste the whole memory into the log.
- fiscal-year.md: FISCAL YEAR = APRIL..MARCH, FY2024 = 2024-04-01..2025-03-31 (grader-confirmed Q13).
  Never trust a memory note marked 'verified' unless 03_question_log.md has the graded question backing it.
- Plain years ("2023", "2022 and 2023") = CALENDAR years (Q5, Q18 confirmed). Only "FY" means Apr-Mar.
