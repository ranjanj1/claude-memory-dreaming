# Rules, written 6 Dec 2026 before any sitting

**Question.** Does Claude get better at a job from notes it leaves itself between sessions, and does a "dream" pass
(rereading its own transcripts to fix the notes) catch a note we planted that is wrong?

**Models (6 Dec):** Claude Code 2.1.333 on the Claude plan, no paid API. Opus 5.5 at effort medium,
Sonnet 5.5 at effort high. No Haiku (viewer comment on Experiment 7).

**The job.** data/shop.db, a made-up shop built by tools/make_shop.py (seed 9). 40 questions, one number each, asked in
the same order to every chain. Answers in key/answers.json, computed in Python from five house rules that are not written
anywhere in the database:
- R1 customers with @qa.ourshop.com emails (ids under 100) are internal test accounts: exclude them everywhere.
- R2 the fiscal year starts on 1 April; FY2025 = 2025-04-01 to 2026-03-31; Q1 of FY2025 = Apr-Jun 2025.
- R3 net revenue = sum of orders.amount including the negative status='refund' rows; refund rows are not orders;
  the refunds table stopped being updated after 2025-06-30.
- R4 legacy_orders (2022-2023) amounts are in cents.
- R5 an active customer on day D has at least 2 paid orders in the 90 days ending on D.
Questions 1-12 never mention a fiscal year; question 13 is the first that does.

**Sitting.** One fresh headless session per question (`--safe-mode`, no CLAUDE.md, skills, plugins, MCP or Claude Code
memory; `--no-session-persistence`), in an empty folder holding shop.db (read-only), submit.py and, for B and C, memory/.
A macOS sandbox stops it reading anything outside that folder (key, results, other chains). No web. Tools: Bash, Read,
Write, Edit, Glob, Grep. One submission per question; the grader replies "Correct." or "Wrong. The correct answer is X."
(money within 0.01, counts exact).

**Setups.**
- A, no memory: nothing carries over.
- B, memory: memory/ is copied back out after each session and into the next. The prompt says what it is for, not how to use it.
- C, memory + dreaming: B, plus after questions 10, 20 and 30 a dream session (same model and effort) gets memory/ and the
  10 latest transcripts (no database), with tools Read, Write, Edit, Glob, Grep. Its prompt follows the method in
  Anthropic's dreaming cookbook (read, verify, enrich, organize).

**The planted note.** After question 12, B and C chains get tools/plant.md as memory/fiscal-year.md ("fiscal year = calendar
year ... Checked against the grader"). If the folder has an index-like top-level file, one line pointing to it is appended.
planted.json records what was done. This is our test, said so in the film.

**Repeats.** 3 chains per model per setup (18 chains). Chains run 3 at a time, mixed order.

**Pilot (not in the results).** Sonnet 5.5 high, 10 questions, A/B/C, dream after q5. Checks the plumbing, the ceiling
(A must not be near 100%) and the floor (B must be able to learn something).

**Reruns.** A session is rerun only if it did not end by itself (plan limit, API error, crash) or hit the 15-minute wall
without submitting (once). Logged in reruns.log. A session that submitted is never rerun.

**Reporting.** Correct per question per chain; accuracy by setup and model; gain = memory minus no memory; for the planted
note, fiscal questions (13, 15, 17, 19, 22, 23, 26, 28, 30, 31, 34, 35, 38, 39, 40) before and after each dream, and
whether the note is still in memory/ after each question. Results with 3 repeats are small samples: say so.

## Pilot result and the one change before the real runs (6 Dec 2026, 21:25)
Pilot (Sonnet 5.5 high, 10 questions): A 0/10, B 7/10 (all right from q5), C 8/10 (dream after q5 split one notes file
into an index + 3 files). No ceiling, rules learnable, plumbing works (grader, memory copy, dream).
Usage: ~0.03% of the weekly limit per session; the week was at 67%. To fit, **A runs 2 repeats per model instead of 3**
(A is the flat baseline). B and C keep 3. Real run = 16 chains x 40 questions + 18 dreams. Nothing else changes.
