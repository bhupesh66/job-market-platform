---
paths:
  - "**/*.py"
---

# Python rules

- Type hints on every function. `mypy` must pass.
- `ruff check` and `ruff format` must pass.
- A docstring on every public class and function (one line is fine).
- Config comes from environment variables. No hard-coded URLs, keys or passwords.
- Every network call has a timeout.
- Catch specific errors and give a clear message. No bare `except:`.
- Services use `logging`, not `print`. Exercises may print.
- No magic numbers: use constants or config.
- Pass dependencies in through `__init__` so tests can use fakes.
- Tests never use the real network, Kafka or database.
