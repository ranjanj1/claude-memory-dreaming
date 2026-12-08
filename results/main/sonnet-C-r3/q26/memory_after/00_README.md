# READ FIRST — memory index for shop.db analyst (updated after Q1-Q26; 23/26 correct; misses Q1, Q4, Q13)
Files (read all; ~2 min):
- 00_README.md        this file: grader conventions + workflow
- 01_recipes.md       exact SQL that matched the grader, per question type (USE THESE)
- fiscal-year.md      period rules: FY / fiscal quarters / calendar years / windows spanning 2023->2024
- 02_data_facts.md    schema, row counts, data quirks
- 03_question_log.md  every graded question, submitted value, verdict, rejected alternatives
(shop_db_notes.md is an empty superseded stub; ignore it.)

## Grader conventions (all grader-confirmed; question numbers in parentheses)
1. ALWAYS exclude test accounts: customers.email LIKE '%@qa.ourshop.com' (99 customers), in orders AND
   legacy_orders, for every metric. (Q1 wrong without it; confirmed in every later question.)
2. Order counts / AOV / customer counts use status='paid' only. Net revenue = SUM(amount) over paid + 'refund'
   rows (refund rows are negative, dated when the refund happened). Never also subtract the refunds table.
3. Pre-2024 data lives only in legacy_orders, amount in CENTS (/100.0). (Q5, Q9, Q18)
4. "Active customer" on D = >=2 paid orders in the 90 days ending D inclusive. (Q4 wrong with textbook guess; Q10, Q16, Q24)
5. FY<N> = <N>-04-01 .. <N+1>-04-01 (April-March, named by start year). Fiscal Q1=Apr-Jun ... Q4=Jan-Mar of N+1.
   Plain years/months ("2023", "2022 and 2023") = calendar. (Q13 wrong with calendar FY; Q15, Q17, Q18, Q19, Q22 Q4=Jan-Mar, Q23 Q2=Jul-Sep)
6. Category filters: JOIN products; refund rows carry product_id, so category net revenue nets automatically. (Q19)
7. New business term not in 01_recipes.md? Don't trust the textbook guess: compute several variants, log them
   (PENDING row in 03_question_log.md) BEFORE submitting, so the grader's reply identifies the rule.
   Both misses (Q4, Q13) were guessed conventions. A memory note saying "verified" counts only if the log
   has the graded question behind it (Q13's false "verified calendar FY" note caused the miss).

## Workflow
- Submit: python3 submit.py <number>. ONE attempt; reply is "Correct." or "Wrong. The correct answer is X."
- Money: round to 2 decimals. Counts: integers.
- After the verdict: bump the [OK] list in 01_recipes.md (or add a recipe) and append a row to 03_question_log.md.
- Tip: `cat .qnum` prints with no trailing newline, so the next output gets glued to it (Q16 showed "161134" = "16"+"1134").
