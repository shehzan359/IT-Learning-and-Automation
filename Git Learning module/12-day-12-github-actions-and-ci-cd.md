# Day 12: GitHub Actions and CI/CD

## Goals
Understand workflow triggers, jobs, steps, and artifacts; add a basic validation workflow.

## Workflow location
GitHub Actions workflow files live under `.github/workflows/` and use YAML. Example for validating Markdown files on pushes and pull requests:
```yaml
name: Markdown checks
on:
  push:
  pull_request:
jobs:
  markdown:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Check files are present
        run: test -f README.md
```
This is a minimal example; a real project should use suitable linters or tests.

## Key concepts
- Event: what starts the workflow, such as `push` or `pull_request`.
- Job: a group of steps executed on a runner.
- Step: an action or shell command.
- Runner: the machine environment, such as `ubuntu-latest`.
- Artifact: a file saved from a run for later download.

## Guided lab
1. Add a workflow under `.github/workflows/markdown-check.yml`.
2. Commit it on a feature branch and open a PR.
3. Inspect the **Actions** tab or PR checks.
4. Introduce a controlled failing condition in a practice branch, observe the failure log, then fix and push.
5. Confirm the check passes.

## Safe practices
Use least-privilege permissions for workflow tokens. Pin third-party actions to reviewed versions or commit SHAs according to project policy. Do not print secrets in logs.

## Checkpoint
Explain which event triggered the run, which job failed or passed, and which log line identifies the cause.

## Troubleshooting
Check YAML indentation, event filters, file path, and run logs. A workflow only runs for events matching its trigger and branch filters.
