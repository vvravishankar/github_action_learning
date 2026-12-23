# GitHub Actions Learning Lab - Python + JSON CI/CD

A hands-on project that teaches **Git** and **GitHub Actions** by building a small
CI/CD pipeline for a Python application. It starts with a "hello world" workflow and
ends with a branch-driven pipeline that promotes code **DevEnv → QaEnv → main**
(DEV → QA → PROD), validating JSON configuration and Python code at each step.

## Table of contents
1. [Learning objectives](#learning-objectives)
2. [Project overview](#project-overview)
3. [Folder structure](#folder-structure)
4. [Prerequisites and local setup](#prerequisites-and-local-setup)
5. [Usage examples](#usage-examples)
6. [Git commands with examples](#git-commands-with-examples)
7. [GitHub Actions concepts](#github-actions-concepts)
8. [Workflow execution and job dependencies](#workflow-execution-and-job-dependencies)
9. [CI/CD process: dev → qa → main](#cicd-process-dev--qa--main)
10. [Pull requests and branch protection](#pull-requests-and-branch-protection)
11. [Troubleshooting and common errors](#troubleshooting-and-common-errors)
12. [Learning outcomes](#learning-outcomes)
13. [Ideas to extend the project](#ideas-to-extend-the-project)

## Learning objectives
- Understand workflows, events, jobs, steps, actions and runners.
- Control execution order with `needs:` (sequential, parallel, fan-in, fan-out).
- Validate Python (`py_compile`) and JSON (JSON Schema) automatically.
- Drive environment-specific behaviour from the Git branch.
- Practise the Git branching and pull-request workflow used on real teams.
- Diagnose failing pipelines.

## Project overview
`main.py` merges shared settings (`config.json`) with per-environment settings
(`environments.json`) and prints the result. `validate_json.py` checks a JSON file
against a JSON Schema. Eight workflows, ordered from simplest to most realistic,
show how to automate those checks in GitHub Actions.

## Folder structure
```
github_action_learning/
├── .github/
│   └── workflows/                 # GitHub only reads workflows from this exact path
│       ├── firstworkflow.yml      # 1  hello world
│       ├── secondworkflow.yml     # 2  parallel jobs
│       ├── sequential.yml         # 3  job chain with needs
│       ├── parallelrun.yml        # 4a fan-in
│       ├── parallerun2.yml        # 4b fan-out
│       ├── python_validation.yml  # 5  single-job validation pipeline
│       ├── custom_validation.yml  # 6  custom validator, 3 jobs
│       └── custom_validation2.yml # 7  DEV/QA/PROD branch-driven CI/CD
├── docs/
│   ├── git-commands.md            # Git cheat sheet with examples
│   ├── github-actions-concepts.md # glossary + rules of thumb
│   ├── workflows.md               # guide to each workflow and its job graph
│   ├── branching-and-cicd.md      # dev -> qa -> main, PRs, branch protection
│   └── troubleshooting.md         # errors and fixes
├── tests/
│   └── test_scripts.py            # pytest tests for both scripts
├── main.py                        # loads + merges config for an environment
├── validate_json.py               # JSON Schema validator (exit 1 on failure)
├── config.json                    # shared application config
├── environments.json              # DEV / QA / PROD database settings
├── schema.json                    # schema for config.json
├── environment_schema.json        # schema for environments.json
├── requirements.txt               # pytest, jsonschema
└── .gitignore
```
The scripts and JSON files stay at the repository root because the workflows and the
scripts use relative paths to them.

## Prerequisites and local setup
- [Git](https://git-scm.com/downloads) 2.x
- Python 3.12 or newer (CI uses 3.12)
- A GitHub account (free is enough to run the workflows)
- Optional: [GitHub CLI](https://cli.github.com/) (`gh`) to trigger and watch runs

```bash
# 1. Clone and enter the project
git clone https://github.com/<your-user>/github_action_learning.git
cd github_action_learning

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate          # macOS / Linux / Git Bash:  source .venv/Scripts/activate
.venv\Scripts\Activate.ps1         # Windows PowerShell

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create the branches used by the pipeline (if you start from an empty repo)
git switch -c DevEnv && git push -u origin DevEnv
git switch -c QaEnv  && git push -u origin QaEnv
```

## Usage examples
Run from the repository root:
```bash
python validate_json.py            # validates config.json against schema.json
python main.py                     # DEV (default)
python main.py QA                  # case-insensitive: qa, QA, Qa
python main.py PROD
python main.py STAGING             # -> "Invalid environment: STAGING", exit code 1
python -m pytest -v                # run the tests
```
Sample output of `python main.py QA` (abridged):
```
Starting JSON parsing...
JSON parsed successfully!
Project Name: <from config.json>
Environment: QA
Version: 1.0

Database Details:
Host: qa-db-server
Port: 5432
Database: <qa database name>
```
Run a workflow in GitHub: **Actions → choose a workflow → Run workflow**, or
```bash
gh workflow run "Sequential Python Pipeline"
gh run list --limit 5
gh run watch
```

## Git commands with examples
Short version - full cheat sheet in [docs/git-commands.md](docs/git-commands.md).
```bash
git status                                  # what changed?
git add .                                   # stage changes
git commit -m "Add job 103 to config"       # save a snapshot
git push origin DevEnv                      # publish to GitHub
git pull origin DevEnv                      # fetch + merge remote work
git switch -c feature/my-change DevEnv      # new branch from DevEnv
git log --oneline --graph --all             # visualise history
git restore <file>                          # discard local edits
```

## GitHub Actions concepts
| Term | Meaning |
|------|---------|
| Workflow | YAML file in `.github/workflows/` |
| Event | What starts it: `push`, `pull_request`, `workflow_dispatch` |
| Job | Set of steps on one runner; parallel by default |
| Step | A shell command (`run`) or reusable action (`uses`) |
| Runner | Fresh VM (`ubuntu-latest`) that executes a job |
| `needs` | Makes one job wait for others |

More detail in [docs/github-actions-concepts.md](docs/github-actions-concepts.md).

## Workflow execution and job dependencies
```
Sequential (sequential.yml)       install ──> validate ──> execute
Fan-in     (parallelrun.yml)      install ─┐
                                  validate ┴─> execute
Fan-out    (parallerun2.yml,      install ─┬─> validate
            custom_validation.yml)         └─> execute
```
Key point: **every job runs on its own clean runner**, so each job repeats checkout and
Python setup. Steps inside one job share the same machine (see `python_validation.yml`).
The per-workflow walkthrough is in [docs/workflows.md](docs/workflows.md).

## CI/CD process: dev → qa → main
```
feature ──PR──> DevEnv ──PR──> QaEnv ──PR──> main
                  │              │            │
                DEV            QA           PROD
```
`custom_validation2.yml` runs on a **push to `DevEnv`**, and when a **PR is merged into
`QaEnv` or `main`**. It validates the JSON schema, compiles the Python and runs `main.py`
with the environment derived from the branch (`DevEnv→DEV`, `QaEnv→QA`, `main→PROD`).
Full walkthrough: [docs/branching-and-cicd.md](docs/branching-and-cicd.md).

## Pull requests and branch protection
Open a PR for every promotion:
```bash
gh pr create --base QaEnv --head DevEnv --title "Promote DevEnv to QA"
```
Protect `QaEnv` and `main` (Settings → Branches): require PRs, at least one approval,
passing status checks and no force pushes. Note that the current pipeline runs *after* a
merge; to use it as a gate, also trigger the validation on `pull_request: [opened, synchronize]`
and mark it required. Details in [docs/branching-and-cicd.md](docs/branching-and-cicd.md).

## Troubleshooting and common errors
| Problem | Quick fix |
|---------|-----------|
| Workflow not visible / no "Run workflow" button | File must be under `.github/workflows/`, have `workflow_dispatch`, and exist on the default branch |
| `Invalid environment branch` | Run workflow 7 from `DevEnv`, `QaEnv` or `main` only |
| `ModuleNotFoundError: jsonschema` | Add `pip install -r requirements.txt` to that job |
| `FileNotFoundError: config.json` | Add the `actions/checkout` step / run from repo root |
| Merge conflict | Edit the `<<<<<<<` markers, `git add`, `git commit` |

Full table: [docs/troubleshooting.md](docs/troubleshooting.md).

## Learning outcomes
After working through this project you can:
- write and read GitHub Actions workflows and explain each section;
- design sequential, parallel, fan-in and fan-out job graphs;
- use conditions (`if`), expressions (`${{ }}`), caching and marketplace/Docker actions;
- validate configuration with JSON Schema and fail a pipeline on bad data;
- map Git branches to environments and promote changes via pull requests;
- read pipeline logs to diagnose failures.

## Ideas to extend the project
- Run `pytest` in CI and add a status badge to this README.
- Validate `environments.json` with `environment_schema.json` in the pipeline.
- Add a `pull_request` validation gate, then make it a required check.
- Use GitHub **Environments** with required reviewers for PROD, and **Secrets** for real credentials.
- Add a matrix build (Python 3.11 / 3.12 / 3.13).
- Upload results as an artifact; add a scheduled (`cron`) workflow.

> Sample data in the JSON files is illustrative; do not commit real credentials or hostnames.
