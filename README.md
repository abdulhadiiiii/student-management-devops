# Student Management System – DevOps Pipeline 

A Flask web application (Add / View / Update / Delete students) delivered through an end-to-end
DevOps workflow: Git + GitHub, GitHub Actions CI, pytest, Docker + Docker Compose (PostgreSQL),
Terraform (Docker provider), Ansible and Docker Compose deployment.

```
.
├── app/                     Flask application (models, routes, templates, CSS)
├── tests/                   pytest suite (9 tests)
├── .github/workflows/ci.yml GitHub Actions pipeline          -> Task 2, 3
├── Dockerfile               Container image                  -> Task 4
├── docker-compose.yml       App + PostgreSQL services        -> Task 4, 7
├── terraform/               IaC with the Docker provider     -> Task 5
├── ansible/                 Inventory, playbook, template    -> Task 6
└── scripts/git_workflow.sh  Builds the Git history           -> Task 1
```

**Prerequisites (all free/open-source):** Git, Python 3.12, Docker (Docker Desktop or Engine with the
Compose plugin), Terraform, Ansible (on Linux/WSL/Ubuntu).

---
