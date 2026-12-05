# Day 5: Git pull, fetch, and clone

## Goals
Copy a repository, retrieve remote updates safely, and synchronize local work.

## Clone a repository
```bash
git clone https://github.com/OWNER/REPOSITORY.git
cd REPOSITORY
git remote -v
git status -sb
```
Cloning creates a local repository, downloads history, and configures the source remote, usually named `origin`.

## Fetch before integrating
```bash
git fetch origin
git branch -r
git log --oneline --decorate --graph --all
```
Fetch downloads remote commits and updates remote-tracking references such as `origin/main`; it does not change the current branch's files.

## Pull
```bash
git pull --ff-only
```
Pull fetches and integrates updates into the current branch. Fast-forward-only is a useful beginner default because it stops if histories have diverged instead of making a merge commit automatically. Review the branch and working tree before pulling.

## Guided lab
1. Clone a practice repository into a new folder.
2. On GitHub, make a small README edit.
3. Run `git fetch origin`; inspect the difference with `git log HEAD..origin/main --oneline`.
4. Integrate with `git pull --ff-only`.
5. Confirm the file changed and `git status -sb` shows the branch is synchronized.

## Concepts
- `origin`: conventional remote name, not a special Git keyword.
- `origin/main`: local reference to the last fetched remote branch state.
- `git pull`: fetch plus integration (merge by default; can be configured to rebase).

## Troubleshooting
- “local changes would be overwritten”: inspect and commit or safely stash your work before integrating.
- Diverged branches: inspect `git status` and history; choose merge or rebase deliberately.
- Wrong remote: inspect `git remote -v` before changing it.

## Checkpoint
Describe why fetch is useful when you want to inspect incoming commits before changing your working branch.
