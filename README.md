<<<<<<< HEAD
# github-actions-todo-demo
Initial repo for Github setting
=======
>>>>>>> origin/main
# GitHub Actions Todo Demo

Small Python CLI and pytest suite used to teach continuous integration with GitHub Actions.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
pytest -v
todo add "learn GitHub Actions"
todo list
```

## Layout

| Path | Purpose |
|------|---------|
| `src/todo/` | Todo store and `todo` CLI |
| `tests/` | pytest examples |
| `.github/workflows/ci.yml` | Runs tests on every push/PR to `main` |

CI also runs through Docker. See `docs/docker_github_actions.md` for Docker/Actions setup and local commands, or `docs/github_actions_steps.md` for the original workflow walkthrough.

## Remote

```text
git@github.com:dallen1083/github-actions-todo-demo.git
```
