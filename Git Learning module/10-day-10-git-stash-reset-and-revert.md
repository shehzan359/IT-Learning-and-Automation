# Day 10: Git stash, reset, and revert

## Goals
Temporarily set work aside and choose safe ways to undo changes.

## Stash
```bash
git status
git stash push -m "work in progress"
git stash list
git stash show -p stash@{0}
git stash pop
```
A stash temporarily stores working-tree changes so you can switch context. Use `git stash -u` to include untracked files. A stash is local; do not treat it as a backup.

## Reset
```bash
git reset --soft HEAD~1
git reset --mixed HEAD~1
```
Reset moves the current branch pointer. `--soft` keeps changes staged; `--mixed` (default) keeps changes unstaged. `--hard` also overwrites the working tree and can permanently discard work. Do not use it unless you have checked and intentionally accept the loss.

## Revert
```bash
git revert COMMIT_SHA
```
Revert creates a new commit that undoes an earlier commit. It is generally safer for commits already shared with others because it preserves history.

## Safe practice lab
Use a disposable repository. Make two commits, stash an uncommitted edit, restore it, then use `git revert` on the second commit. Inspect each result with `git status` and `git log --oneline`. Try reset only in the disposable repository and observe where the change remains.

## Decision guide
- Uncommitted work, short interruption: stash.
- Undo a published commit without rewriting history: revert.
- Rework recent private commits: reset, after checking branch and backup state.

## Checkpoint
Before undoing anything, identify whether the change is committed, staged, or shared. Keep a clean backup when experimenting.
