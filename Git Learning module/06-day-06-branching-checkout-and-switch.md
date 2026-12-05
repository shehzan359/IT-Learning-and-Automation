# Day 6: Branching, checkout, and switch

## Goals
Create isolated work on a branch, move between branches, and understand when a branch can be removed.

## Commands
```bash
git branch
git switch -c feature/readme-improvements
# make and commit a change
git switch main
git switch feature/readme-improvements
git branch -vv
```
A branch is a movable name pointing to a commit. `git switch -c` creates and checks out a branch. Prefer `switch` for branch navigation; `checkout` is an older multi-purpose command.

## Guided lab
1. Start with a clean working tree.
2. Create `feature/add-usage-notes`.
3. Edit a file and commit the change on the feature branch.
4. Switch to `main`; confirm the feature change is absent from that branch's working tree.
5. Switch back and inspect the commit.
6. After merging in Day 7, remove the merged branch with `git branch -d feature/add-usage-notes`.

## Additional commands
```bash
git switch -c topic origin/main  # start from a remote-tracking branch
git branch -m old-name new-name  # rename a local branch
git branch -d branch-name        # delete merged local branch
git branch -D branch-name        # force delete; may discard unique commits
```
Do not force-delete a branch until you have confirmed its commits are no longer needed.

## Branch naming
Use clear, short names such as `feature/user-guide`, `fix/login-timeout`, or `docs/git-notes`.

## Troubleshooting
Git may refuse to switch when edits would be overwritten. Commit the changes or use `git stash` after understanding it. Do not assume switching branches deletes committed work.

## Checkpoint
Show the current branch with `git branch --show-current`, and explain why a feature branch helps keep work isolated.
