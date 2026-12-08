# memory/ index — READ THIS FIRST (then rules.md; others as needed)

- rules.md        Grader's conventions + copy-paste SQL recipes per question type. All CONFIRMED by grader.
- data_facts.md   Schema, row counts, date ranges, data quirks/traps already checked (don't re-investigate).
- question_log.md Past questions, answers, grader verdict, rejected alternatives (to spot repeats).

Workflow that has worked (10/12 correct; the 2 misses were Q1, before the QA filter was known, and Q4,
before the "active customer" definition was known):
1. Read README + rules.md. Identify question type -> use the recipe.
2. If the period is 2022-2023 -> legacy_orders (cents). 2024-01..2026-06 -> orders.
3. If a term is undefined and not in rules.md: compute ALL candidate values, write them into
   question_log.md BEFORE submitting (one submission only), then reverse-engineer from grader reply.
4. After the verdict, update question_log.md (and rules.md if a new convention was learned).
