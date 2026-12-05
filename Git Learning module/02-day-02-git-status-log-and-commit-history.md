# Day 2: Git status, log, and commit history

## Goals
Read repository state and understand the sequence of saved commits.

## Commands to practice
```bash
git status
git log --oneline
git log --oneline --decorate --graph --all
git show
git show --stat
git diff
```
`git status` reports the current branch and changed, staged, or untracked files. `git log` shows commits from newest to oldest. `git show` displays a commit and its changes. `git diff` compares working-tree changes with the index; it does not include staged changes.

## Guided lab
1. Create `status-lab.md` and write a sentence.
2. Run `git status`; note that the file is untracked.
3. Stage and commit it (review Day 3 if needed).
4. Change the sentence and run `git diff`.
5. Stage the edit and compare `git diff --cached`.
6. Commit again and inspect `git log --oneline --graph` and `git show HEAD`.

## Reading history
A commit contains a snapshot, author metadata, a message, and links to parent commit(s). The short hash identifies it. `HEAD` names the current commit; a branch name points to a commit.

## Practice questions
- Which files are untracked?
- Which changes are staged?
- Which commit introduced the latest change?
- What does `git diff HEAD` show compared with `git diff --cached`?

## Checkpoint
Explain the difference between working-tree changes and staged changes. Use `git status` before deciding what to commit.

## Troubleshooting
If `git log` says there are no commits, create the first commit. Use `git log --all` when you want to include commits reachable from other local branches.
