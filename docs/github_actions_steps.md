# GitHub Actions teaching steps

Walkthrough for the **github-actions-todo-demo** project: local tests first, then push so Actions runs the same checks in the cloud.

**Demo copy in this Project:** `github-actions-todo-demo/` (repo root when you teach from Cursor).

**SSH remote:**

```text
git@github.com:dallen1083/github-actions-todo-demo.git
```

You can also use your Desktop copy at `/Users/dallen/Desktop/github-actions-todo-demo/` — keep it in sync with the Project folder if you use both.

---

## Step 1 — Run tests locally

From the demo repo root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
pytest -v
```

Try the CLI:

```bash
todo add "write CI workflow"
todo list
todo done 0
todo list
```

**Goal:** Green pytest locally before any Git push.

---

## Step 2 — Understand the workflow file

Open `.github/workflows/ci.yml`. On every `push` or `pull_request` to `main`, GitHub:

1. Checks out the code
2. Installs Python 3.12
3. Installs `requirements.txt` and the package (`pip install -e .`)
4. Runs `pytest -v`

If tests fail in the workflow, the run shows a red X — same as breaking the build on a team.

---

## Step 3 — Initialize Git (first time only)

If the folder is not already a repository:

```bash
git init
git add .
git commit -m "Add todo demo and CI workflow"
git branch -M main
```

---

## Step 4 — Connect GitHub (SSH)

Ensure GitHub SSH works (`ssh -T git@github.com`).

Add or update `origin`:

```bash
git remote add origin git@github.com:dallen1083/github-actions-todo-demo.git
# or, if origin exists:
git remote set-url origin git@github.com:dallen1083/github-actions-todo-demo.git
```

---

## Step 5 — Push and watch Actions

```bash
git push -u origin main
```

Open **Actions** on the repo:

<https://github.com/dallen1083/github-actions-todo-demo/actions>

Click the latest workflow run and expand the **Run tests** step to see pytest output.

---

## Step 6 — Teach failure vs success (optional)

1. Temporarily break a test (e.g. change an assertion in `tests/test_store.py`).
2. Commit and push.
3. Show the failed CI run.
4. Revert, push again, show green.

This mirrors how real teams catch regressions before merge.

---

## Helper script

`docs/push-to-github.sh` automates venv, pytest, `git init`, and push. Pass your repo path if it is not on the Desktop:

```bash
bash docs/push-to-github.sh /path/to/github-actions-todo-demo
```