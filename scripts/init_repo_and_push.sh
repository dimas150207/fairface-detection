#!/usr/bin/env bash
set -e

# Helper script to initialize git repo, commit files and create GitHub repo using gh CLI
# Requirements: git, gh (GitHub CLI)

REPO_NAME="fairface-streamlit"
REMOTE_NAME="origin"

if ! command -v git >/dev/null 2>&1; then
  echo "git is required. Install git and retry." >&2
  exit 1
fi

if ! command -v gh >/dev/null 2>&1; then
  echo "gh (GitHub CLI) is not installed. Install it or create the repo manually." >&2
  echo "You can still run 'git init', 'git add .', 'git commit -m "Init"' and push to your remote." >&2
  exit 1
fi

git init
git add .
git commit -m "Initial commit: Streamlit FairFace app + Docker & GH Actions"

echo "Creating GitHub repository (public) and pushing..."
gh repo create "$REPO_NAME" --public --source=. --remote=$REMOTE_NAME --push

echo "Repository created and pushed. Configure GitHub Actions secrets if needed (e.g., IMAGE registry credentials)."
