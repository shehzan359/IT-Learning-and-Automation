# Day 8: Pull requests and code reviews

## Goals
Propose branch changes through a pull request (PR), review the diff, and respond to feedback.

## Prepare a change
```bash
git switch -c docs/improve-setup
# edit files
git diff
git add README.md
git diff --cached
git commit -m "docs: clarify setup instructions"
git push -u origin docs/improve-setup
```

## Open a PR on GitHub
Choose the pushed branch as the compare/head branch and the repository's main branch as the base. Write a clear title and description:
- What changed?
- Why was it needed?
- How can a reviewer verify it?
- Link any related issue when applicable.

## Review checklist
- Does the change solve the stated problem?
- Are the diff and scope easy to understand?
- Are tests or manual checks described?
- Are secrets, unrelated files, or generated artifacts included?
- Are README links and instructions correct?

Use GitHub's **Files changed** view to comment on specific lines. Treat feedback as a request to improve the work; push follow-up commits to the same branch. The PR updates automatically.

## Practice
Open a draft PR in a practice repository, inspect its diff, add a review comment, make one requested improvement, and observe the PR update. Merge only when the review and checks are complete and repository policy permits it.

## After merge
```bash
git switch main
git pull --ff-only
git branch -d docs/improve-setup
```

## Checkpoint
Explain the difference between pushing a branch and opening a PR: push uploads commits; a PR asks for review and integration.
