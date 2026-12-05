# Day 14: Forking, open-source contribution, and releases

## Fork and clone
A fork is your GitHub copy of another user's repository. Clone your fork locally and name the original repository `upstream`:
```bash
git clone git@github.com:YOUR-USER/PROJECT.git
cd PROJECT
git remote add upstream https://github.com/ORIGINAL-OWNER/PROJECT.git
git remote -v
``
Use the repository's preferred URL and contribution instructions.

## Contribute safely
```bash
git fetch upstream
git switch main
git merge --ff-only upstream/main
git switch -c docs/fix-typo
# make a focused change
git diff
git add path/to/file
git commit -m "docs: correct installation example"
git push -u origin docs/fix-typo
```
Open a PR from your fork branch to the original repository's default branch. Read `CONTRIBUTING.md`, code of conduct, license, and issue guidance first. Keep the change focused and respond constructively to review.

## Releases
A release describes a stable project version. Maintainers commonly create a version tag, publish release notes, and attach relevant artifacts. Do not create a release in someone else's repository unless you have permission.

## Practice
Fork a repository that welcomes contributions, make a documentation correction, and prepare a PR. If you do not want to publish a contribution, keep the exercise in a private practice repository.

## Checkpoint
Explain `origin` (your fork) versus `upstream` (the source repository), and identify the base and compare branches of your PR.

## Troubleshooting
Before updating your branch, inspect local changes. If upstream has changed, fetch and integrate according to contribution guidance. Do not force-push shared branches without coordinating.
