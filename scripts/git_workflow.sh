#!/usr/bin/env bash
# Task 1 helper: builds the required Git history (main, development, feature branch,
# 3+ meaningful commits, feature merged into development).
# Usage: bash scripts/git_workflow.sh https://github.com/<your-username>/student-management-devops.git
set -euo pipefail

REMOTE_URL="${1:?Usage: $0 <github-repo-url>}"

git init -b main
git config user.name  >/dev/null || git config user.name  "Abdul Hadi"
git config user.email >/dev/null || git config user.email "your-email@example.com"

# Commit 1: application source
git add app wsgi.py requirements.txt requirements-dev.txt setup.cfg .gitignore
git commit -m "feat: add Student Management System (Flask) with CRUD operations"

# Commit 2: automated tests + CI
git add tests .github
git commit -m "test: add pytest suite and GitHub Actions CI pipeline"

# Commit 3: containerization
git add Dockerfile .dockerignore docker-compose.yml .env.example
git commit -m "build: add Dockerfile and Docker Compose with PostgreSQL"

# Commit 4: IaC + configuration management + docs
git add terraform ansible scripts README.md
git commit -m "ops: add Terraform (Docker provider), Ansible playbook and documentation"

git remote add origin "$REMOTE_URL"
git push -u origin main

# development branch
git checkout -b development
git push -u origin development

# feature branch: add a small meaningful change, then merge into development
git checkout -b feature/student-search
python3 - <<'PY'
import pathlib
p = pathlib.Path("app/routes.py")
s = p.read_text()
s = s.replace(
    '    students = Student.query.order_by(Student.id).all()\n',
    '    q = request.args.get("q", "").strip()\n'
    '    query = Student.query\n'
    '    if q:\n'
    '        query = query.filter(Student.name.ilike(f"%{q}%"))\n'
    '    students = query.order_by(Student.id).all()\n')
p.write_text(s)
PY
git add app/routes.py
git commit -m "feat: add search by name on the students list"
git push -u origin feature/student-search

git checkout development
git merge --no-ff feature/student-search -m "Merge feature/student-search into development"
git push origin development

echo "Done. Screenshot: git log --oneline --graph --all and the GitHub branches page."
