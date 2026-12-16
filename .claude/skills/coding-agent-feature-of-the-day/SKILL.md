---
name: coding-agent-feature-of-the-day
description: Teaches one feature of the coding agent per day using the current project day as the example. Use when the user asks which feature to learn today, or says feature of the day.
---

# Feature of the day

The user is building a project while learning all the features of Claude Code. Teach one feature a day, tied to today's task in `docs/daily-plan.md`.

## Order of features (adjust to fit the day's task)

1. `CLAUDE.md` and memory: project rules that load every session.
2. Plan mode: agree a plan before any edits.
3. Slash commands and custom commands in `.claude/commands/`.
4. Skills: write one small skill for a routine task.
5. Subagents: delegate a focused job such as code review.
6. Hooks: run `cargo fmt` or `ruff` automatically after edits.
7. MCP servers: connect a tool such as GitHub or a database.
8. Plugins: bundle skills, commands and hooks.
9. Permissions and settings: allow lists and safe defaults.
10. Headless mode and scripts: run it from the terminal or CI.
11. Git workflow: branches, commits and pull requests.

## Steps

1. Read `NOTES.md` to see which features are already covered. Pick the next one that fits today's task. Do not repeat a covered feature unless asked.
2. Explain the feature in 4 short sentences: what it is, why developers use it, and one real example from this project.
3. Give one try-it step of about 10 minutes that uses today's real files, with the exact command or setting.
4. Say how to check that it worked.
5. Add one line to `NOTES.md` under a features heading, such as `Feature: Plan mode (Day 4).`

## Rules

- Simple, short English. No jargon without a one-line explanation.
- Hands-on first, theory second.
- Never change the project plan. Free tools only.
