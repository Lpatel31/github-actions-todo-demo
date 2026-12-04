#!/usr/bin/env bash
# Push the demo to GitHub — run from repo root or pass the folder as $1.
set -euo pipefail

REPO_ROOT="${1:-$HOME/Desktop/github-actions-todo-demo}"
REMOTE_URL="${GIT_REMOTE_URL:-git@github.com:dallen1083/github-actions-todo-demo.git}"

cd "$REPO_ROOT"

echo "Using repo at: $REPO_ROOT"

echo "== Step 1: tests =="
python3 -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
pytest -v

if [[ ! -d .git ]]; then
  echo "== Step 1: git init =="
  git init
  git add .
  git commit -m "Add todo demo and CI workflow"
fi

echo "== Step 3: push to GitHub =="
git branch -M main
if git remote get-url origin &>/dev/null; then
  git remote set-url origin "$REMOTE_URL"
else
  git remote add origin "$REMOTE_URL"
fi
git push -u origin main

echo "Done. Actions: https://github.com/dallen1083/github-actions-todo-demo/actions"