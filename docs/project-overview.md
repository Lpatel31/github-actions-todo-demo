# Project overview: GitHub Actions demo

## Purpose

Teach **automated testing** and **GitHub Actions** using a minimal Python todo app — no web stack, no database. Students write and run **pytest**, add a **CI workflow**, then push to GitHub and read the Actions log.

## What's in the demo repo

| Piece | Location |
|-------|----------|
| In-memory todo logic | `src/todo/store.py` |
| `todo` CLI (`add`, `list`, `done`, `clear`) | `src/todo/cli.py` |
| Tests | `tests/test_store.py` |
| Packaging | `pyproject.toml`, `requirements.txt` |
| CI | `.github/workflows/ci.yml` |

## Documentation map

| Doc | Use |
|-----|-----|
| `docs/github_actions_steps.md` | Step-by-step teaching script (local tests → push → Actions UI) |
| `docs/push-to-github.sh` | Optional one-shot push helper |
| `docs/project-location.md` | Where the live copy lives on your Mac |
| `github-actions-todo-demo/README.md` | Student-facing quick start inside the repo |

## Git remote (SSH)

```text
git@github.com:dallen1083/github-actions-todo-demo.git
```

## Success criteria for a lesson

- `pytest -v` passes locally
- `git push` triggers a workflow run on `main`
- The Actions run shows a passing **Run tests** step
- Students can explain what happens when a test fails on CI