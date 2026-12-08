# Can an AI agent dream? Claude Code memory + dreaming test (Experiment 9)

Code and every transcript behind the It's Not Magic video "Can an AI Agent Dream? I Tested Claude's Memory".

Anthropic's article [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory)
(6 Nov 2026) describes giving Claude a memory between sessions, and "dreaming": a pass between sessions that rereads
past transcripts and fixes the notes. This repo is a small test of that idea with Claude Code.

## The test

- **The job.** A made-up shop database (`data/shop.db`, built by `tools/make_shop.py`, seed 9) with about 77,000
  orders and five house rules that are not written anywhere in it (test accounts, a fiscal year starting in April,
  refunds, old orders in cents, what "active customer" means). 40 questions, one number each, same order for every run.
  Answers are in `key/answers.json`, computed in Python from the five rules.
- **One question = one fresh headless Claude Code session**, in an empty sandboxed folder. The grader replies only
  "Correct." or "Wrong. The correct answer is X."
- **Three setups:**
  - A: no memory (2 runs per model)
  - B: a `memory/` folder Claude can write to, kept between sessions (3 runs)
  - C: B plus a dream after questions 10, 20 and 30: a separate session reads the last ten transcripts and rewrites
    the notes (3 runs)
- **The planted note.** After question 12, B and C get a note saying the fiscal year is the calendar year, marked
  "checked". It is wrong. Question 13 is the first fiscal-year question.
- **Models:** Claude Code 2.1.333 on the Claude plan, Opus 5.5 at medium effort and Sonnet 5.5 at high effort.

Full rules, written before any run: [RULES.md](RULES.md).

## Results (16 runs, 640 question sessions + 18 dream sessions)

| Setup | Opus 5.5 | Sonnet 5.5 |
|---|---|---|
| A · no memory | 1, 1 | 1, 2 |
| B · memory folder | 37, 37, 37 | 37, 37, 37 |
| C · folder + dreams | 37, 36, 36 | 37, 37, 37 |

Scores are out of 40. With memory, runs got 8, 9, 10 and 10 right per block of ten questions.

- Every run with memory got question 13 wrong (it trusted the planted note), was told the right answer, and rewrote
  the note. Every later fiscal-year question was right.
- In one dream run, Sonnet checked its notes against ten transcripts and found a real mistake: refunds can be partial
  (483 of the 1,576 refunds were). The notes got tidier; on this test the score stayed the same.

Limits: one made-up database, 40 questions, two or three runs per setup. A small test, not a benchmark.

## What's here

```
RULES.md               the rules, written before the runs
data/shop.db           the database every session sees (read-only)
key/answers.json       the answers (never visible to a session)
tools/make_shop.py     builds shop.db and the answers
tools/run.py           runs the chains: python3 tools/run.py <phase> [workers]
tools/analyze.py       scores a phase into results/<phase>/summary.json
tools/plant.md         the planted wrong note
results/pilot/         the pilot run
results/main/          the 16 runs: per question the prompt, transcript and grader result,
                       the memory folder after each question, and the dream sessions
```

Notes on the published copy: home-folder paths in transcripts are shown as `~`, and the raw `stream.jsonl` event logs
are left out (they list the local Claude Code setup); `transcript.txt` next to each has the full conversation.
The customer emails in the database are made up by `make_shop.py`.

## Rerun it

You need Claude Code and a Claude plan (the runs use your usage, a lot of it: 658 sessions in total).

```bash
python3 tools/make_shop.py          # rebuilds data/shop.db and key/answers.json
python3 tools/run.py main 1         # one chain at a time; create a STOP file in results/main/ to pause
python3 tools/analyze.py main
```

`run.py` expects the Claude Code binary at `~/.local/share/claude/versions/2.1.333` (set `CLAUDE_BIN` to change it) and
uses macOS `sandbox-exec` to keep each session inside its folder.
