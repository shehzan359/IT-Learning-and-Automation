# Day 1: Git installation, configuration, and repository setup

## Goals
Install or verify Git, set your author identity, and create a repository. Git records snapshots; GitHub hosts a remote copy.

## 1. Verify installation
Run `git --version`. If the command is missing, install Git using your operating system's package manager or the official Git installer, then open a new terminal and check again.

## 2. Set your identity
Use the name and email you want recorded in commits:
```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global --list
```
Use `--local` instead of `--global` to configure only the current repository. These values label commits; they are not login credentials.

## 3. Create a practice repository
```bash
mkdir git-practice
cd git-practice
git init
git status
```
Create a file named `README.md`, add a short description, then inspect it with `git status`.

## 4. Inspect configuration and repository
```bash
git config --show-origin --get user.name
git rev-parse --show-toplevel
git branch --show-current
```

## Practice
Create a folder called `notes`, add `notes/day-01.md`, and record the Git version and repository path. Identify which settings are global and which are local.

## Checkpoint
You can explain the difference between Git and GitHub, locate the repository root, and see an untracked file in `git status`.

## Troubleshooting
- “not a git repository”: change into the repository directory.
- Wrong commit identity: set the correct local or global `user.name` and `user.email` before committing.
- Avoid putting passwords or tokens in Git configuration or files.
