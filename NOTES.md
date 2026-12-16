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