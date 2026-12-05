# Day 3: Git add, staging, and commit

## Goals
Select changes deliberately, review the staged snapshot, and create a useful commit.

## Workflow
```bash
git status
git add README.md
git diff --cached
git commit -m "docs: add project overview"
git status
```
The staging area (index) is the proposed next snapshot. `git add` copies the current version of a path into that snapshot. A commit records what is staged; it does not automatically include every modified file.

## Guided lab
1. Edit two files, such as `README.md` and `notes.md`.
2. Stage only `README.md` with `git add README.md`.
3. Run `git status` and `git diff --cached`; verify the other edit is not staged.
4. Commit the staged change.
5. Stage and commit the remaining file separately.
6. Confirm both commits using `git log --oneline`.

## Useful commands
```bash
git add -p                 # choose individual change hunks
git diff                   # unstaged changes
git diff --cached          # staged changes
git restore --staged FILE  # unstage without discarding edits
git commit                 # open the configured editor for a message
```
Use `git add -A` only after reviewing what it will include. Avoid committing generated files, secrets, or unrelated changes.

## Commit message pattern
Use a short imperative summary, for example `docs: explain setup steps` or `fix: handle empty input`. Keep one logical change per commit so history is easy to review.

## Checkpoint
Before every commit, inspect `git status` and `git diff --cached`. After committing, verify the working tree is clean.

## Recovery
If you staged the wrong file, use `git restore --staged FILE`. This keeps the working-tree edits. Do not use reset or clean commands casually; they can discard work.
