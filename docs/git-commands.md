# Git Commands Cheat Sheet (with examples)

All examples use this repository's branch names: `DevEnv`, `QaEnv`, `main`.

## Setup (once per machine)
```bash
git config --global user.name  "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
git config --list                         # verify
```

## Get a repository
```bash
git init                                  # turn the current folder into a repo
git clone https://github.com/<user>/<repo>.git
git remote -v                             # list remotes (usually "origin")
git remote add origin https://github.com/<user>/<repo>.git
```

## Everyday workflow
```bash
git status                                # what changed?
git add main.py                           # stage one file
git add .                                 # stage everything (check .gitignore first)
git commit -m "Add QA environment config" # save a snapshot locally
git push origin DevEnv                    # upload commits (first time: git push -u origin DevEnv)
git pull origin DevEnv                    # download + merge remote changes
git fetch --all --prune                   # download refs without merging
```

## Branches
```bash
git branch                                # list local branches (* = current)
git branch -a                             # include remote branches
git switch DevEnv                         # change branch   (older: git checkout DevEnv)
git switch -c feature/add-logging DevEnv  # create a branch from DevEnv and switch to it
git branch -d feature/add-logging         # delete a merged branch
```

## Inspecting history
```bash
git log --oneline --graph --all           # compact visual history
git diff                                  # unstaged changes
git diff --staged                         # staged changes
git show <commit-sha>                     # one commit in detail
```

## Merging and promoting between environments
```bash
# Local merge (normally you use a Pull Request on GitHub instead - see branching-and-cicd.md)
git switch QaEnv
git pull origin QaEnv
git merge DevEnv
git push origin QaEnv
```

## Undoing things (safe options first)
```bash
git restore main.py                       # discard UNSTAGED edits to a file
git restore --staged main.py              # unstage but keep edits
git revert <commit-sha>                   # new commit that undoes an old one (safe for shared branches)
git commit --amend -m "Better message"    # fix the LAST commit (only if not pushed)
git stash        # park uncommitted work     |  git stash pop   # bring it back
```
> `git reset --hard` and `git push --force` can destroy work. Avoid them on shared branches (`QaEnv`, `main`).

## Resolving a merge conflict
1. `git status` shows files marked *both modified*.
2. Open each file, find `<<<<<<<`, `=======`, `>>>>>>>`, keep the right content, delete the markers.
3. `git add <file>` then `git commit` (merge) or `git rebase --continue`.
