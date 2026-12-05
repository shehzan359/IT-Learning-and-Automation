# Day 7: Merge and merge conflicts

## Goals
Integrate a completed branch and resolve a simple text conflict.

## Normal merge
```bash
git switch main
git status
git merge --no-ff feature/readme-improvements
git log --oneline --graph --decorate --all
```
A merge combines histories. Git may fast-forward when no competing commit exists; `--no-ff` records an explicit merge commit for this exercise.

## Create a practice conflict
1. Create and commit a change to the same line on `main`.
2. Create another branch from the previous common commit; change that same line differently and commit.
3. Switch to `main` and merge the branch. Git should pause with a conflict.
4. Run `git status` and open the conflicted file.

Conflict markers look like:
```text
<<<<<<< HEAD
version on the current branch
=======
version from the branch being merged
>>>>>>> feature/branch
```
Edit the file to the intended final content and remove all marker lines. Review carefully; choosing one side blindly can lose valid work.

## Finish or cancel
```bash
git diff
git add path/to/resolved-file
git status
git commit
```
A merge conflict resolution is recorded in the merge commit. To cancel an in-progress merge before committing, use `git merge --abort`.

## Checkpoint
Run `git diff --check`, inspect the final file, and verify the graph shows both lines of work joining.

## Troubleshooting
If Git reports conflicts in several files, resolve each one and stage each resolved file. Do not delete conflict markers without deciding what the final content should say.
