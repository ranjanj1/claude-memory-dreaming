# READ FIRST — shop.db analyst memory (after Q1-Q38: 35/38 correct; misses Q1, Q4, Q13, all before rules existed)
!! Tool output is TRUNCATED at ~2-3 KB. `cat memory/*` in Q21-Q30 cut off inside 01_recipes.md, so later files
!! were never seen. Read files ONE AT A TIME: `cat memory/00_README.md`, then `cat memory/01_recipes.md`, etc.
Files:
- 00_README.md        this file: rules + one-line recipes (enough for every question type seen so far)
- 01_recipes.md       full SQL per question type, with [OK] grader-matched values and rejected alternatives
- fiscal-year.md      period rules (FY, fiscal quarters, windows that cross 2023->2024)
- 02_data_facts.md    schema, row counts, data quirks
- 03_question_log.md  every graded question: submitted value, verdict, alternatives
(shop_db_notes.md = empty stub, ignore.)

## Grader rules (all grader-confirmed; question numbers in parentheses)
1. ALWAYS exclude test accounts: JOIN customers c ... AND c.email NOT LIKE '%@qa.ourshop.com' (99 customers),
   in orders AND legacy_orders, every metric. (Q1 wrong without it; every later Q confirms.)
2. Order count / AOV / distinct customers: orders.status='paid' only. Net revenue = SUM(amount) over ALL rows
   (paid + negative 'refund' rows, dated when refunded). Never subtract the refunds table too.
3. Before 2024 only legacy_orders exists: amount in CENTS (/100.0), no status column, no refunds.
   orders starts 2024-01-01. A window crossing 2024-01-01 = legacy part + orders part (Q30).
4. "Active customer" on D = >=2 paid orders in the 90 days ending D inclusive; no signup filter. (Q4 miss; Q10,16,24,29,36)
5. FY<N> = <N>-04-01 .. <N+1>-04-01 (Apr-Mar, named by START year). Fiscal Q1=Apr-Jun, Q2=Jul-Sep,
   Q3=Oct-Dec, Q4=Jan-Mar of N+1 (all four confirmed). Plain years/months = calendar. (Q13 miss)
6. Category: JOIN products p ON p.id=o.product_id AND p.category='<Cat>'; refund rows carry product_id. (Q19, Q28)
7. Never filter on signup_date (667 customers ordered before signup; Q21 alt with that filter was wrong).
8. Unfamiliar term? Don't guess the textbook meaning. Compute variants, add a PENDING row to the log, then submit.

## One-line recipes (dates: created_at >= '<start>' AND created_at < '<end-exclusive>')
- Orders count:   count(*) orders, paid, non-QA
- Net revenue:    round(sum(amount),2) orders, non-QA, all statuses  | pre-2024: sum(l.amount)/100.0 legacy, non-QA
- AOV:            round(avg(amount),2) orders, paid, non-QA (gross; refunds not netted)
- Customers who ordered: count(DISTINCT customer_id), paid, non-QA  | pre-2024: same on legacy_orders
- Active on D:    see 01_recipes.md (window date('<D>','+1 day','-90 days') .. < date('<D>','+1 day'))

## Workflow
- Submit: python3 submit.py <number>. ONE attempt; reply "Correct." or "Wrong. The correct answer is X."
- Money: 2 decimals. Counts: integers.
- Before submit: append PENDING row to 03_question_log.md. After: mark it, bump [OK] list in 01_recipes.md, update score above.
- `cat .qnum` has no trailing newline; use `echo "q=$(cat .qnum)"` (Q16 showed "161134" = "16"+"1134").
