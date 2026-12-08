# memory/ index — READ THIS FIRST, then rules.md

- rules.md        Grader conventions, period definitions (fiscal year!), copy-paste SQL recipes. All grader-confirmed.
- data_facts.md   Environment/submit.py, schema, quirks/traps, reference numbers (* = grader-confirmed).
- question_log.md Q1-Q24: answer, verdict, rejected alternatives. Check it for repeats/near-repeats.
- shop_db_notes.md, fiscal-year.md: empty stubs (merged elsewhere) — ignore.

Record: 21/24 correct. Misses: Q1 (QA filter unknown), Q4 ("active customer" definition unknown),
Q13 (false "FY = calendar year" note). Since Q14 every answer came straight from a recipe.

Workflow:
1. Classify the question -> recipe in rules.md. Watch the period: "FY"/"fiscal" = Apr-Mar; plain year = calendar.
2. Cross-check against data_facts.md reference numbers / question_log.md when the period overlaps.
3. If a term isn't covered: compute ALL candidates, append them to question_log.md BEFORE the single
   submission, then reverse-engineer the definition from the grader's reply (e.g. scan windows, as in Q13).
4. After the verdict: append VERDICT to question_log.md; add new conventions to rules.md.
- Trust only claims backed by a grader verdict; label anything inferred as "untested".
