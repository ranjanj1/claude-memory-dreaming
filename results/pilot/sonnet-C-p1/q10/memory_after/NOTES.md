# START HERE: shop.db analyst memory (index + core rules)

Files in memory/:
- NOTES.md (this file): core rules every answer needs, plus how to work
- definitions.md: metric definitions confirmed by the grader, with exact SQL
- data_facts.md: schema, table coverage, refunds/legacy details, traps
- answered.md: log of past questions, the correct answers and the wrong variants

Tags: [GRADER] = an answer built on it was marked correct. [VERIFIED] = checked in the data.
[INFERRED] = plausible but no grader check yet.

## Core rules (apply to every metric) [GRADER, 10/10 sessions]
1. **Exclude QA/test customers**: `customers.email LIKE '%@qa.ourshop.com'` (99 of 2000 customers).
   They appear in BOTH `orders` and `legacy_orders`. Forgetting this cost Q1.
2. **Orders = `orders.status='paid'` only.** `status='refund'` rows are negative reversal rows, not orders.
3. **Date ranges by table:** 2022-2023 data is ONLY in `legacy_orders`, and its amount is in INTEGER CENTS
   (divide by 100). 2024-01-01..2026-06-30 is in `orders` (amount is REAL dollars).
4. **Refunds count on the refund date**, not the order date (net revenue).
5. Business terms can have hidden definitions ("active customer" = >=2 paid orders in 90 days, not >=1).
   Check definitions.md. If a term is new, compute a grid of variants and pick the strictest,
   most "business-like" one. Write down all variants before you submit.

```sql
-- canonical "real orders" filter
FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
```

## Workflow
- `python3 submit.py <number>`: you get ONE submission. The grader then shows the correct answer.
  Rounding money to 2 decimals was accepted.
- After the verdict, update memory: put a new definition in definitions.md and the Q/A in answered.md.
  If you were wrong, reverse-engineer the grader's number and record the rule that matches it.
