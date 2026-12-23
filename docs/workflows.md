# Workflow Guide - run the examples in order

Each lesson builds on the previous one. All lesson workflows are **manual**
(`workflow_dispatch`): open **GitHub -> Actions -> pick the workflow -> Run workflow**.
Or use the CLI: `gh workflow run "<workflow name>"`.

| # | File | Workflow name | Teaches | Job graph |
|---|------|---------------|---------|-----------|
| 1 | `firstworkflow.yml` | Myfirstjob | trigger, job, steps | `first-job` |
| 2 | `secondworkflow.yml` | Mysecondjob | jobs run in parallel by default | `second-job` ∥ `Bye-Jobs` |
| 3 | `sequential.yml` | Sequential Python Pipeline | `needs:` chain, setup-python, Docker action | install → validate → execute |
| 4a | `parallelrun.yml` | Job Dependency Example | fan-in (`needs:` list) | (install ∥ validate) → execute |
| 4b | `parallerun2.yml` | Parallel Job Execution | fan-out | install → (validate ∥ execute) |
| 5 | `python_validation.yml` | Python and JSON Validation | one job, many steps | `validate` |
| 6 | `custom_validation.yml` | Custom Python and JSON Validation | custom validator + pip cache | install → (validate ∥ execute) |
| 7 | `custom_validation2.yml` | DEV QA PROD - Python JSON CI Pipeline | **branch-driven CI/CD** | single job, auto-triggered |

## Reading the job graph
In the run summary GitHub draws the dependency graph. A job box is:
- **grey/queued** - waiting for its `needs:`
- **yellow** - running, **green** - passed, **red** - failed, **grey slash** - skipped (an upstream job failed or `if:` was false)

## Dependency patterns
```yaml
# Sequential:   A -> B -> C
B: { needs: A }
C: { needs: B }

# Fan-out:      A -> (B, C)
B: { needs: A }
C: { needs: A }

# Fan-in:       (A, B) -> C
C: { needs: [A, B] }
```
To run a downstream job even if an upstream one failed, add `if: always()` (or `if: failure()`).

## Lesson 7 in detail (the CI/CD workflow)
Steps: checkout → setup Python → `pip install` → `validate_json.py` → `py_compile` → `main.py <ENV>`.

| Event | Base/branch | `main.py` runs with |
|-------|-------------|---------------------|
| push | `DevEnv` | `DEV` |
| PR merged | into `QaEnv` | `QA` |
| PR merged | into `main` | `PROD` |
| manual | `DevEnv` / `QaEnv` / `main` | `DEV` / `QA` / `PROD` |
| manual | any other branch | **fails** (`Invalid environment branch`) |

## What the scripts do
- **`main.py [ENV]`** merges `config.json` (shared) with the `ENV` block of `environments.json`
  and prints project, database and job details. Defaults to `DEV`. Exit code 1 on any error.
- **`validate_json.py`** validates `config.json` against `schema.json`. Exit code 1 on failure.
- **`environment_schema.json`** describes `environments.json` (DEV/QA/PROD each need a
  `database` with `host`, `port`, `name`). No workflow uses it yet - `tests/test_scripts.py` does.
  Extending `validate_json.py` to also check it is a good exercise.
