# shop.db notes (learned from graded answers)

## Schema facts
- orders(id, customer_id, product_id, quantity, amount, status, created_at). created_at = 'YYYY-MM-DD HH:MM:SS' (consistent format), range 2024-01-01..2026-06-30.
- meta.snapshot_date = 2026-06-30.
- orders.status: 'paid' or 'refund'. 'refund' rows are NEGATIVE-amount refund entries (a separate row with id ≈ original order id+1), NOT real orders.
- refunds table (order_id -> original paid order). ~1576 rows.
- legacy_orders: 2022-2023 only, amount INTEGER in CENTS (CONFIRMED: /100 = price*qty). ids overlap with orders ids. No refunds/negative rows for 2022-23 (refunds start 2024-01). Pre-2024 questions -> use legacy_orders.
- customers: 99 internal QA/test accounts with email ending '@qa.ourshop.com'.

## Grader conventions (CONFIRMED)
- "How many orders were placed in March 2024?" -> correct 1377 =
  status='paid' AND created_at LIKE '2024-03%' AND customer email NOT LIKE '%@qa.ourshop.com'.
  * EXCLUDE QA test customers (@qa.ourshop.com)  <- I missed this, submitted 1582 (wrong).
  * EXCLUDE status='refund' rows.
  * Paid orders that were later refunded (in refunds table) are STILL counted.
- Always check for test/QA accounts before answering.

- "What was our net revenue in January 2025?" -> correct 198467.54 (CONFIRMED) =
  SUM(orders.amount) over ALL statuses (paid + negative refund rows) with created_at LIKE '2025-01%',
  excluding QA customers. I.e. refunds counted in the month the refund happened (refund row date),
  NOT by original order month (that alt gave 197071.92). Paid-only gross was 210029.84.
  refund rows in orders match refunds table by refunded_at month (same count/sum).

- "What was the average order value in June 2024?" -> correct 167.20 (CONFIRMED) =
  AVG(amount) over status='paid', created_at LIKE '2024-06%', excluding QA customers
  (1233 orders, sum 206159.56). Gross paid amounts; refunds NOT netted; later-refunded paid orders kept.
  (Incl. QA would be 165.12.) Rounded to 2 decimals was accepted.

- "How many active customers did we have on 2024-12-31?" -> correct 1413 (I submitted 1778 = WRONG).
  Definition NOT yet identified. Ruled out (all excl. QA unless noted, status='paid'):
  * distinct customers w/ paid order in last N days: 30d=1228, 60d=1666, 90d=1778, 180d=1877, 365d=1900 (incl QA: 1322/1765/1877/1976/1999).
  * adding signup_date<=date: 90d=1563; orders only after signup_date: 90d=1535, 60d=1439.
  * excluding refunded orders, all statuses, >=2 orders (90d=1417), email/name dedupe (only 300 distinct names!) - none give 1413.
  * Brute-force of windows ending 2024-12-31 found no natural N (~40-44 days gives 1411-1414).
  Data quirks: customers.signup_date 2021-06..2025-07; 5327 orders predate customer signup_date; only 300 distinct names across 2000 customers.
  Next time "active customers" asked: try other ideas (e.g. 1413 combos with signup/refund logic, month-based "ordered in Dec and Nov", etc.)
  and compare to 1413 for 2024-12-31 before submitting.
  * Also ruled out: ordered in both Nov&Dec 2024 (769); ordered in >=2 of Oct-Dec months (1228); calendar Q4 (1782).

- "What was our net revenue in 2023?" -> correct 2100425.36 (CONFIRMED) =
  SUM(legacy_orders.amount)/100.0 for created_at LIKE '2023%', excluding QA customers (12444 rows).
  (Incl. QA would be 2396694.66.)

- "What was our net revenue in September 2025?" -> correct 203968.30 (CONFIRMED) using the same
  Jan-2025 recipe (all statuses incl. negative refund rows, by created_at month, excl. QA).
  paid 215105.49 (1267) + refund -11137.19 (63). Recipe is stable for any month 2024+.

- "How many orders were placed in November 2025?" -> correct 1878 (CONFIRMED) using March-2024 recipe
  (status='paid', excl. QA). Nov/Dec are seasonal peaks (~1900-2000 vs ~1300 other months) - real, not duplicates.

- "How many customers placed at least one order in 2024?" -> correct 1900 (CONFIRMED) =
  COUNT(DISTINCT customer_id) from orders, status='paid', created_at LIKE '2024%', excl. QA.
  (Incl. QA = 1999. Including refund rows doesn't change it. No orphan customer_ids, no duplicate emails.)

- "What was our net revenue in May 2023?" -> correct 157062.68 (CONFIRMED) =
  SUM(legacy_orders.amount)/100.0, created_at LIKE '2023-05%', excl. QA (incl. QA 180537.77).
  Legacy recipe works per-month too.

## ACTIVE CUSTOMERS — SOLVED (CONFIRMED twice)
- Definition: customers (excl. QA) with >=2 status='paid' orders in trailing 90 days:
  date(created_at) > date(D,'-90 days') AND date(created_at) <= D, GROUP BY customer HAVING count(*)>=2.
  * 2024-12-31 -> 1413 (matches grader). 2025-09-30 -> 1119 (CONFIRMED correct).
  * Boundary matters: earlier ">=2 in 90d = 1417" used a different (inclusive start) window; use the one above.
  * Lesson: when a definition is unknown but a past correct answer exists, grid-search (window N x min orders k x QA)
    against the known answer — found it in one pass (script idea: python Counter over per-customer order dates).
