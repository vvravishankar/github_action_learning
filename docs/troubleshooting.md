# Troubleshooting and Common Errors

## GitHub Actions
| Symptom | Likely cause | Fix |
|---|---|---|
| Workflow not listed in Actions tab | File is not in `.github/workflows/` at the repo root, wrong extension, or not pushed | Check path; `git push` |
| "Run workflow" button missing | No `workflow_dispatch:` trigger, or the file is not on the default branch | Add the trigger; the manual button reads the workflow from the default branch (`main`) |
| Workflow did not trigger on push | `push:` commented out, or branch not in `branches:` | Uncomment / add the branch |
| Pipeline ran on a PR that was just closed | `types: [closed]` fires for non-merged closes | Keep `if: github.event.pull_request.merged == true` |
| `Invalid environment branch: <name>` | Workflow 7 started manually from another branch | Run it from `DevEnv`, `QaEnv` or `main` |
| `ModuleNotFoundError: No module named 'jsonschema'` | `pip install -r requirements.txt` missing in *that* job | Each job has its own runner; install in every job that needs it |
| `can't open file 'main.py'` / `FileNotFoundError: config.json` | Missing `actions/checkout`, or script run from the wrong directory | Add the checkout step; run from the repo root |
| `Error parsing JSON: Invalid environment: X` | Argument not DEV/QA/PROD | `python main.py QA` |
| `FAILED: JSON validation error: 'version' is a required property` | `config.json` violates `schema.json` | Fix the JSON or the schema |
| `JSONDecodeError` | Trailing comma, missing quote, BOM | Validate with `python -m json.tool config.json` |
| Docker action fails to pull | Registry/network problem or image removed | Re-run; or use `validate_json.py` instead (no Docker) |
| YAML error "mapping values are not allowed here" | Indentation (tabs not allowed) or missing space after `:` | Use 2 spaces; lint with an editor YAML plugin |
| Job skipped (grey) | An upstream `needs:` job failed or `if:` was false | Fix the upstream job |
| Different behaviour on different branches | Workflow file differs per branch | Merge workflow changes through DevEnv -> QaEnv -> main |

**Debugging tips:** open the failed step's log; use **Re-run failed jobs**; add `run: env | sort`
or `run: ls -la` to inspect the runner; set repo secret `ACTIONS_STEP_DEBUG=true` for verbose logs.

## Git
| Symptom | Fix |
|---|---|
| `fatal: not a git repository` | Run inside the repo folder, or `git init` |
| `error: failed to push some refs ... (fetch first)` | `git pull --rebase origin <branch>` then push again |
| `CONFLICT (content): Merge conflict in ...` | See "Resolving a merge conflict" in [git-commands.md](git-commands.md) |
| `Permission denied` / auth failed on push | Sign in with `gh auth login` or use a personal access token / SSH key |
| `You have divergent branches` | `git pull --rebase` (or `git config pull.rebase false`) |
| Committed a file you should not have | `git rm --cached <file>`, add to `.gitignore`, commit. **If it held a secret, rotate it** - history keeps it |
| Accidentally on the wrong branch with changes | `git stash`, `git switch <right-branch>`, `git stash pop` |
| `warning: LF will be replaced by CRLF` (Windows) | Harmless line-ending notice; silence with `git config core.autocrlf true` |

## Local Python
| Symptom | Fix |
|---|---|
| `Python was not found` (Windows Store prompt) | Install Python, or use `py` / the venv interpreter `.venv\Scripts\python.exe` |
| `ModuleNotFoundError: jsonschema` | Activate the venv and `pip install -r requirements.txt` |
| PowerShell blocks `Activate.ps1` | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
