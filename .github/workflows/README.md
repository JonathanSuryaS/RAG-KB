# GitHub Actions (CI)

Roadmap step 4 (see docs/architecture.md). The workflow file (`ci.yml`) is added at that step; a
placeholder workflow would fail on GitHub, so it is not created yet.

**Planned `ci.yml`**, on every pull request into `staging` and `main`:
1. Set up Python 3.11 with `uv`
2. Install the project with dev dependencies
3. `pytest tests/`: the unit tests (filter, cleaning, rewriting, grading) need no API keys
4. Optional later: a code style check (ruff), and a small evaluation on the 21 practice questions that
   fails if scores drop (needs API keys stored as GitHub secrets)
