# Day 9: README, .gitignore, and Git tags

## README
A useful README explains what the project does, prerequisites, setup, usage, and how to contribute. Keep commands copyable and verify links. Example headings:
```markdown
# Project name
## Overview
## Requirements
## Setup
## Usage
## Contributing
```

## Ignore generated and local files
Create `.gitignore` at the repository root. Example:
```gitignore
# local environment
.env
.venv/
node_modules/

# editor and OS files
.DS_Store
.vscode/
```
Patterns are project-specific. Never commit secrets. If a file is already tracked, adding it to `.gitignore` will not untrack it; use `git rm --cached FILE` only after verifying the file should remain locally but leave version control.

## Tags
Tags mark important commits, often releases:
```bash
git tag
git tag -a v1.0.0 -m "First learning module release"
git show v1.0.0
git push origin v1.0.0
git push origin --tags
```
Annotated tags store a message and metadata and are generally preferred for releases. Use a consistent versioning scheme agreed by the project.

## Guided lab
Improve a practice README, ignore a local-only file, confirm `git status` does not list it, create an annotated tag, and inspect the tag target.

## Checkpoint
Verify the README setup steps in a fresh clone. Confirm ignored files do not contain credentials and the tag points to the intended commit.

## Troubleshooting
Use `git check-ignore -v PATH` to see which ignore rule applies. If a tag was already published, coordinate before moving it; other people may rely on it.
