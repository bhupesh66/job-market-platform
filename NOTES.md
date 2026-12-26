# Notes

## Project goal
Build a job market platform: Rust collector, Python processor, Kafka, lakehouse (Parquet/Delta), Airflow, Spark and dbt, AI extraction and search, FastAPI, Streamlit, Kubernetes, CI/CD. Free tools only.

## Daily time
4h project, 6 days a week. No AI-learning or interview-prep blocks in this plan; I follow my own playlists for those. The day-by-day plan is in docs/daily-plan.md.

## Current week
Week 1: setup, Git and Docker basics, Python exercises (see exercises/week1).

## Decisions (one line each: what and why)
- Second microservice is Python, not Java (my choice, Dec 2026).

## Learning log (two lines per AI tool or concept: what worked, what did not)

## Interview stories

Day1:setup python ,git , simple exercise

## Progress
- Day 1 done (Sun 13 Dec 2026). Doing days 2 and 3 on Tue 15 Dec. See docs/daily-plan.md.
Day 2 Docker installed, hello-world works. Virtual environment created.
Day 3 :
docker installed, docker compose redpanda and kafka ui and new topc created "raw-ads".
run succesfully checked it on kafka ui.

Day 4 built: Python producer sends 5 ads to raw-ads; consumer reads and prints them. Lag 0 in Kafka UI.
Day 4 blocked: unfilled ____ blanks, stray ; after poll, topic typo "aw-ads". Learned: topic stores data, consumer only reads; offsets per group.

Day 5 done (Thu 17 Dec 2026):
- exercises/day5_dedup.py: read ads.json, removed duplicate ads by "id" using a set, saved the clean ads to data/ads_clean.csv with csv.DictWriter. The skills list is joined into one text with ", ".
- exercises/day5_api.py: called the JobTech search API once (q="data engineer", limit=5, no API key) with requests, printed each headline, saved the full response to data/jobtech_sample.json (data/ is in .gitignore, so not committed).
- The response is a dictionary. The ads are in the "hits" list. "total" is a dictionary like {"value": 79}.
- Useful ad fields for the collector (project day 8): id, headline, description, employer, occupation, workplace_address, webpage_url, application_deadline.
- Learned: always set a timeout on requests. To do next time: add response.raise_for_status() so errors are not hidden. The API stops at offset 2000, so narrow the search instead of paging further.
- Committed as "Day 5: dedup, CSV, JobTech API sample".

Day 6 built: Rust collector skeleton in services/collector-rust (cargo run prints hello). Added a Claude Code hook that runs ruff after every edit.
Day 6 blocked: cargo not found in the VS Code terminal (old terminal session; fixed by restarting). In Rust every new variable needs `let`.

Day 8 built: Python collector in services/collector. It fetches one page (10 ads) from JobTech with httpx and turns each ad into a typed JobAd (Pydantic). Run it with `python -m collector`.
Day 8 bugs fixed: `List` not imported, `self.client` vs `self._client`, `return` inside the loop. Claude made the fixes and wrote the two tests; I still need to practise these.

Day 9 built: the collector downloads 1,000 ads (10 pages of 100) and saves them to data/ads.jsonl, one ad per line. Settings are read from .env with pydantic-settings. The client is async (httpx.AsyncClient).
Day 9 learned: JobTech allows at most 100 ads per page. "data engineer" has only about 95 ads, so the search is now "utvecklare". Async is not faster yet, because pages are still fetched one after another (day 14 changes that).
Day 9 blocked: undid __main__.py and models.py by mistake. Commit more often. Claude wrote the day 9 code; I still need to practise it.

Day 10 built: the collector tries again when the website has a temporary problem (waits 1, 2, then 4 seconds), sends at most 5 requests per second, and has its own error classes. Tests use a fake website that fails on purpose.
Day 10 learned: try again on a timeout, 429 and 5xx. Do not try again on 400, because our request is wrong. Claude wrote the day 10 code; I still need to practise it.

## Concepts
- Day 9, HTTP vs HTTPS: HTTPS locks the message on the way, so nobody can read or change it. A login page needs it so that nobody can steal the password and get into another person's account.

## Claude Code features
- Day 6, hook: .claude/settings.json runs `ruff check --fix` and `ruff format` after every Edit or Write by Claude. Tested on a messy file: unused imports removed, spacing fixed.
- Day 8, rules: .claude/rules/python.md holds the Python code standard. It is for Python files only (see `paths` at the top).
- Day 9, hook: .claude/settings.json also runs `mypy services/collector` after every Edit or Write by Claude. If there is a type mistake, Claude sees it and must fix it.
- Day 10, permissions: .claude/settings.json stops Claude from reading or changing .env, and makes it ask before git push. Still to do: test it in a new session.
