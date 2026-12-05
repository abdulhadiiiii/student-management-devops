# Student Management System – DevOps Pipeline (SEN-429, Assignment 2)

**Student:** Abdul Hadi | **Class:** BSE-7A | **Bahria University, Karachi Campus**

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

## Task 1 – Source Code Management

1. On GitHub create an empty public repository named `student-management-devops`.
2. From the project folder run:
   ```bash
   bash scripts/git_workflow.sh https://github.com/<your-username>/student-management-devops.git
   ```
   This creates `main` and `development`, makes 5 meaningful commits, creates
   `feature/student-search`, and merges it into `development`.
3. **Screenshots:** `git log --oneline --graph --all`, GitHub *Branches* page, GitHub *Commits* page.
4. **Submit:** repository URL.

## Task 2 – Build and Continuous Integration

The workflow `.github/workflows/ci.yml` runs on every push/PR to `main` and `development`:
checkout → set up Python → install dependencies (build) → flake8 → pytest → Docker image build.

- **Screenshots:** GitHub → *Actions* tab → green run with both jobs expanded.
- **Submit:** `ci.yml` + screenshot.

## Task 3 – Automated Testing and Code Quality

`tests/test_app.py` contains 9 tests (add, view, update, delete, duplicate email, validation, 404,
health/version). They run automatically in CI. Run locally:
```bash
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements-dev.txt
flake8 .
pytest -v
```
- **Screenshots:** terminal output of `flake8 .` (no errors) and `pytest -v` (9 passed), plus the CI
  test step in GitHub Actions.

## Task 4 – Containerization with Docker

```bash
docker build -t student-management:1.0.0 .          # build the image
docker images | grep student-management
docker run -d --name sms-single -p 5000:5000 student-management:1.0.0   # port mapping 5000:5000
# open http://localhost:5000 then clean up:
docker rm -f sms-single

cp .env.example .env
docker compose up -d --build                         # app + PostgreSQL
docker compose ps
```
The app is mapped to **http://localhost:8080** (`8080:5000`); the `db` service is PostgreSQL 16 with a
health check and a persistent volume.
- **Screenshots:** `docker build`, `docker images`, `docker ps`, `docker compose ps`, app in browser.

## Task 5 – Infrastructure as Code (Terraform, Docker provider)

Resources: `docker_image`, `docker_network`, `docker_container` (nginx with an uploaded index page).
Variables: `network_name`, `container_name`, `image_name`, `external_port`. Outputs: network name,
container name, access URL.

```bash
cd terraform
terraform init
terraform validate
terraform plan
terraform apply          # type: yes
terraform output
curl http://localhost:8081      # or open in browser
terraform destroy        # type: yes
```
- **Screenshots:** each command's output (all six).
- If Docker needs a different socket (e.g. Docker Desktop on Windows), set
  `-var 'docker_host=npipe:////./pipe/docker_engine'`.

## Task 6 – Configuration Management (Ansible)

`ansible/inventory.ini` targets the local machine; `playbook.yml` installs system dependencies
(`python3-pip`, `python3-venv`, `git`, `curl`), creates the application directory, renders a
configuration file from a Jinja2 template, and installs Python dependencies into a virtualenv.

```bash
cd ansible
ansible-playbook playbook.yml --syntax-check
ansible-playbook playbook.yml --ask-become-pass      # 1st run: several tasks show "changed"
ansible-playbook playbook.yml --ask-become-pass      # 2nd run: changed=0  -> idempotency
```
- **Screenshots:** both runs with the `PLAY RECAP`. The second run showing `changed=0` is the proof of
  idempotency.
- Windows users: run this inside WSL (Ubuntu).

## Task 7 – Application Deployment and Update

**Deploy (v1.0.0):**
```bash
cp .env.example .env            # APP_VERSION=1.0.0
docker compose up -d --build
```
Open **http://localhost:8080** and demonstrate all four functions: add a student, view the list, edit
a student (Edit → Save), delete a student. Screenshot each step. Also open
`http://localhost:8080/version` (shows 1.0.0).

**Update and redeploy (v1.1.0):**
1. Make a visible change, e.g. in `app/templates/base.html` change the footer text.
2. Set `APP_VERSION=1.1.0` in `.env`.
3. Redeploy:
   ```bash
   docker compose up -d --build
   ```
4. Refresh the browser: the badge shows **v1.1.0**, and the previously added students are still there
   (the PostgreSQL volume persists data). Screenshot before and after.
5. Commit the change to `development` and push; CI runs again.

---

## Submission checklist

- [ ] GitHub repository URL (with `main`, `development`, merged feature branch, 3+ commits)
- [ ] `.github/workflows/ci.yml` + green pipeline screenshot
- [ ] Test scripts + pytest/flake8 screenshots
- [ ] `Dockerfile`, `docker-compose.yml` + screenshots
- [ ] Terraform files + screenshots of all six commands
- [ ] Ansible inventory, playbook + two-run output (idempotency)
- [ ] Running application screenshots (all four functions) + update demo
- [ ] Submitted on or before **Sunday, 13 December 2026**
