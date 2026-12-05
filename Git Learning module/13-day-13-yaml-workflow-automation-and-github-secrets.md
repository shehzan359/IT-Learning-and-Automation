# Day 13: YAML, workflow automation, and GitHub Secrets

## YAML basics
YAML uses indentation to represent structure. Use spaces, not tabs. A colon introduces a mapping value; a dash introduces a list item. Quote strings when punctuation or special characters could be interpreted as YAML syntax.

Example:
```yaml
name: Example workflow
on:
  workflow_dispatch:
jobs:
  greet:
    runs-on: ubuntu-latest
    steps:
      - name: Print a message
        run: echo "Workflow started"
```

## Workflow variables and secrets
Repository or environment secrets are configured in GitHub settings. Reference a secret without writing its value into the workflow:
```yaml
env:
  SERVICE_TOKEN: ${{ secrets.SERVICE_TOKEN }}
```
Only use secrets when the workflow genuinely needs them. Limit who can edit workflows and scope secrets to the smallest appropriate environment. Avoid exposing secrets to untrusted fork pull requests. GitHub masks many secret values in logs, but masking is not a substitute for safe handling.

## Guided lab
1. Add a manually triggered `workflow_dispatch` workflow in a practice repository.
2. Add a non-sensitive repository variable and reference it using `vars.VARIABLE_NAME`.
3. If a real secret is required for a controlled lab, add it in repository settings and reference it as `secrets.NAME`; never place the value in the YAML.
4. Run the workflow and verify the log does not expose sensitive values.
5. Remove lab-only credentials when finished.

## Validation
Check indentation and expression syntax. Review **Settings → Secrets and variables → Actions** to confirm the name and scope. In logs, print only whether a value is configured, never the value itself.

## Checkpoint
Explain the difference between a variable and a secret, and show how a workflow refers to each without embedding a credential.
