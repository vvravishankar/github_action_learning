# GitHub Actions Concepts

| Concept | Meaning | Where you see it here |
|---|---|---|
| **Workflow** | A YAML file in `.github/workflows/` that defines an automated process | every `*.yml` file |
| **Event / trigger** | What starts a workflow (`on:`) | `push`, `pull_request`, `workflow_dispatch` |
| **Job** | A group of steps that runs on one runner. Jobs run in parallel unless `needs:` says otherwise | `install-dependencies`, `validate-code` |
| **Step** | One task inside a job: a shell command (`run:`) or a reusable action (`uses:`) | `pip install -r requirements.txt` |
| **Action** | A reusable packaged step | `actions/checkout@v4`, `actions/setup-python@v5` |
| **Runner** | The machine executing a job. `ubuntu-latest` = fresh GitHub-hosted Linux VM, destroyed afterwards | `runs-on: ubuntu-latest` |
| **needs** | Declares job dependencies | `needs: install-dependencies` |
| **if** | Conditional execution of a job/step | merged-PR filter in `custom_validation2.yml` |
| **Context / expression** | `${{ ... }}` values such as `github.event_name`, `github.ref_name` | branch-to-environment step |
| **env** | Environment variables for a step/job | `INPUT_SCHEMA`, `INPUT_JSONS` |
| **Artifact / cache** | Ways to share files between jobs or runs | `cache: 'pip'` |

## Triggers used in this repo
```yaml
on:
  workflow_dispatch:          # manual "Run workflow" button
  push:
    branches: [DevEnv]        # only pushes to DevEnv
  pull_request:
    branches: [QaEnv, main]   # PRs targeting these branches
    types: [closed]           # fires on merge AND on close-without-merge
```
`push:` is commented out in the lesson workflows on purpose, so only the CI/CD
workflow fires automatically.

## Important rules to remember
1. **Workflow files must live in `.github/workflows/`** at the repository root, and the
   workflow file that runs is the one **on the branch being triggered** (a push to `DevEnv`
   uses `DevEnv`'s copy). Keep the files in sync across branches.
2. **Each job gets a clean machine.** Installing packages in job 1 does not help job 2.
   Repeat setup in each job, or share data via artifacts/cache.
3. **Steps in one job share a machine** and a filesystem, so a single-job pipeline is
   simpler and faster when you do not need parallelism.
4. **A failed step stops the job**; jobs that `needs:` it are skipped.
5. **Pin action versions** (`@v4`, `@v5`) so a surprise upstream change cannot break your pipeline.
6. **Never put secrets in YAML.** Use *Settings -> Secrets and variables -> Actions* and
   reference them as `${{ secrets.NAME }}`.
