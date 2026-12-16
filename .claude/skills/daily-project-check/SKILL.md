---
name: daily-project-check
description: End-of-day check for the job market platform project. Use when the user says day done, end of day, check my day, or review today's work. Reads the plan, checks the exercise and tests, updates NOTES.md, suggests a commit.
---

# Daily project check

The user is building the Job Market Intelligence Platform over 90 days to learn Rust, data engineering and agentic AI. He types the code himself and uses free tools only. The plan in `docs/daily-plan.md` is final: never change it unless he asks.

## Steps

1. Find today's day number. Ask only if `NOTES.md` and the date do not make it clear. Read that day's row in `docs/daily-plan.md`.
2. List what the plan asked for. Compare it with the files that changed today (`git status`, `git diff --stat`). Say which items are done and which are missing.
3. Run the checks that fit the day, and show the real output:
   - Python: `pytest` (inside `.venv`), then `ruff check .` if installed.
   - Rust: `cargo test`, `cargo clippy -- -D warnings`, `cargo fmt --check`.
   - Docker: `docker compose ps` if the day uses Compose.
   If a tool is not installed or the day does not need it, skip it and say so.
4. Review his code in 3 to 5 plain sentences: one thing done well, one to fix. Point to the file and line. Give hints, not full solutions, unless he asks.
5. Update `NOTES.md` Progress with one line, for example `Day 4 done (Sat 19 Dec).` Add one line on what he learned or what broke. Mark a day done only after he confirms it is done.
6. Suggest a commit message in the form `Day N: short summary` and the commands `git add`, `git commit`, `git push`. Never commit or push for him unless he asks.
7. Name tomorrow's task in one sentence.

## Rules

- Use simple, short English.
- Never use real employer data. Keep keys and secrets out of git.
- Do not invent results. If a command fails, show the error and explain it.
- Do not claim a day is done when a required item is missing.
