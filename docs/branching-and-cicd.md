# CI/CD Process: dev -> qa -> main

## Branch model
```
feature/xyz ──PR──> DevEnv ──PR──> QaEnv ──PR──> main
                      │              │            │
                    DEV env        QA env       PROD env
                (auto on push)  (auto on merge) (auto on merge)
```
| Branch | Environment | Purpose | Who merges |
|--------|-------------|---------|-----------|
| `DevEnv` | DEV | integration of day-to-day work | developers |
| `QaEnv` | QA | testing / acceptance | after review |
| `main` | PROD | released, stable code | after approval |

## Step by step
1. **Develop.** Branch from `DevEnv`, commit, push:
   ```bash
   git switch DevEnv && git pull origin DevEnv
   git switch -c feature/add-job-103
   # ...edit...
   git add . && git commit -m "Add job 103"
   git push -u origin feature/add-job-103
   ```
2. **Merge to DEV.** Open a PR `feature/add-job-103 -> DevEnv`, review, merge.
   The push to `DevEnv` triggers the pipeline with `DEV` config.
3. **Promote to QA.** Open a PR `DevEnv -> QaEnv`. When merged, the `pull_request: closed`
   trigger fires and runs with `QA` config.
4. **Promote to PROD.** Open a PR `QaEnv -> main`. When merged, the pipeline runs with `PROD` config.
5. **Check** the *Actions* tab. A red run means fix forward on `DevEnv` and promote again.

Changes always travel *forward* through the branches, never straight to `main`.

## Pull requests
A PR proposes merging one branch into another, gives reviewers a place to comment, and runs checks.
```bash
gh pr create --base QaEnv --head DevEnv --title "Promote DevEnv to QA" --body "Release notes..."
gh pr list
gh pr merge <number> --merge        # or merge in the GitHub UI
```
Good PR habits: small changes, a descriptive title, link the reason/ticket, make sure checks are green.

## Branch protection (recommended for `QaEnv` and `main`)
Configure in **Settings -> Branches -> Add branch protection rule** (or *Rulesets*):
- ✅ Require a pull request before merging
- ✅ Require approvals (at least 1)
- ✅ Require status checks to pass before merging - select the pipeline job
- ✅ Require branches to be up to date before merging
- ✅ Do not allow force pushes / deletions
- Optional: restrict who can push, require signed commits

> **Important:** the current pipeline only runs *after* a merge, so it cannot block one. To make it a
> real gate, add a `pull_request` trigger with `types: [opened, synchronize]` that runs the validation
> steps, and mark that check as *required*. Merge events can then keep deploying.
> Branch protection needs a public repo or a paid plan for private repos.

## Why this design?
- Validates JSON and syntax before any code reaches the next environment.
- One environment per branch gives a clear audit trail of what is where.
- `if: merged == true` prevents running for abandoned PRs.
