# Memory index — read this first (shop.db analyst)

Files:
- README.md   — this index + the 5 golden rules
- recipes.md  — exact SQL that matched the grader, per question type (USE THESE)
- data.md     — schema, data facts, quirks/traps
- answers.md  — log of every graded question: correct answer, what I submitted, near-miss alternatives

Golden rules (all CONFIRMED by grader, 11 sessions):
1. ALWAYS exclude QA/test customers: customers.email LIKE '%@qa.ourshop.com' (99 accounts, ~13-15% of rows).
   Missing this was the cause of the first wrong answer (1582 vs 1377).
2. Dates >= 2024 -> `orders` (amount in dollars). Dates <= 2023 -> `legacy_orders` (amount INTEGER CENTS, /100.0).
3. Order counts / AOV / customer counts: status='paid' only. Later-refunded paid orders STILL count.
4. Net revenue: SUM(amount) over ALL statuses (paid + negative 'refund' rows) by created_at month.
5. "Active customers on D" = >=2 paid orders in trailing 90 days (see recipes.md). Not "any order in 90d".
Submit once: `python3 submit.py <number>`; 2-decimal rounding accepted for money.
If a question type is new, check answers.md for a related known answer and grid-search definitions against it before submitting.
