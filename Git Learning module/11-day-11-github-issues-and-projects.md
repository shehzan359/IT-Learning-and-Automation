# Day 11: GitHub Issues and Projects

## Goals
Track work as issues, organize it in a project board, and connect code changes to the work item.

## Create a useful issue
Write a specific title and include:
- Context and the problem to solve.
- Expected result and acceptance criteria.
- Steps to reproduce for a bug.
- Relevant environment details, while excluding credentials and private data.

Add labels such as `bug`, `documentation`, or `good first issue` when the repository uses them. Assign an owner only when appropriate.

## Organize a project
Create or use a GitHub Project with fields such as Status, Priority, and Due date. Add issues as items and move them through a workflow such as Todo → In progress → Done. Keep the board current and small enough to scan.

## Link issue and code
Reference an issue in a branch name or PR description, for example `docs/issue-12-setup-guide`. A PR description can include `Closes #12`; GitHub closes the issue automatically when that PR is merged into the default branch.

## Practice
Create a practice issue with three acceptance criteria, add it to a project, create a branch for it, and open a PR that links the issue. Confirm the relationship is visible from both pages.

## Checkpoint
A reader should be able to tell what work is requested, how completion will be judged, and who is responsible.

## Troubleshooting
If project fields or automation differ, follow the repository's existing workflow. Avoid duplicate issues; search first and link related items.
