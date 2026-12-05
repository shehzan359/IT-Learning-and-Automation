# Day 15: Final IT automation project and GitHub portfolio

## Project brief
Build a small, safe IT automation project and present it clearly in GitHub. Choose a task that is repeatable and low risk, such as checking disk space, summarizing system information, or validating a folder of configuration files. Avoid scripts that change production systems or collect sensitive data.

## Plan
1. State the problem, users, and expected result.
2. Define inputs, outputs, and failure cases.
3. Choose a language and test environment.
4. Create an issue with acceptance criteria.
5. Create a feature branch and commit in small, understandable steps.

## Repository checklist
- README explains purpose, prerequisites, setup, usage, examples, and limitations.
- `.gitignore` excludes local environments, generated output, and secrets.
- Script validates inputs and reports clear errors.
- Tests or safe manual checks cover normal and invalid input.
- Workflow runs relevant checks on pull requests.
- No passwords, tokens, personal data, or machine-specific paths are committed.
- License and contribution notes match your intentions.

## Suggested workflow
```bash
git switch -c feature/it-health-check
# implement and document
git status
git diff
git add .
git diff --cached
git commit -m "feat: add safe system health check"
git push -u origin feature/it-health-check
```
Open a PR, review the diff, resolve feedback, and merge when checks pass. Tag a version only after the project is ready.

## Portfolio presentation
Pin or highlight the repository if desired. Use a concise description and README screenshots or sample output that contains no private data. Explain the problem, your approach, tools, verification, and what you learned.

## Final reflection
Record: one Git command you can now use confidently; one mistake you learned to recover from; one area to practice; and a link to the project or PR.

## Completion checklist
You can clone, branch, stage, commit, push, pull, resolve a conflict, open a PR, review Actions results, and explain how your project handles safety and secrets.
