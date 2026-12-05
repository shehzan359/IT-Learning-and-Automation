# Day 4: Git push, authentication, and remote repositories (SSH practical)

## Goals
Connect a local repository to GitHub, authenticate using an SSH key, and push a branch.

## 1. Inspect remotes and branch
```bash
git remote -v
git branch --show-current
git status
```
A remote is a named URL, commonly `origin`. A branch is the line of work you will push.

## 2. Create an SSH key
Check for an existing public key first: `ls ~/.ssh/*.pub`. Reuse an appropriate key if present. Otherwise:
```bash
ssh-keygen -t ed25519 -C "you@example.com"
```
Accept the default file path and set a passphrase. Never share or upload the private key (usually `id_ed25519`); only the `.pub` key is added to GitHub.

## 3. Load key and add its public half to GitHub
On macOS:
```bash
eval "$(ssh-agent -s)"
ssh-add --apple-use-keychain ~/.ssh/id_ed25519
pbcopy < ~/.ssh/id_ed25519.pub
```
On Linux, start `ssh-agent`, run `ssh-add ~/.ssh/id_ed25519`, and copy the public-key text with an available clipboard tool. In GitHub, open **Settings → SSH and GPG keys → New SSH key**, paste the public key, and save.

## 4. Test and configure remote
```bash
ssh -T git@github.com
git remote add origin git@github.com:OWNER/REPOSITORY.git
# If origin already exists, update it:
git remote set-url origin git@github.com:OWNER/REPOSITORY.git
git remote -v
git push -u origin HEAD
```
Replace OWNER and REPOSITORY. On first SSH connection, verify the host prompt refers to GitHub before accepting. The success message confirms authentication; GitHub does not provide shell access.

## Practice and verify
Push a small committed change. Confirm the branch appears on GitHub and run `git status -sb`. Record the remote URL format and the result of `ssh -T`, but never record secrets.

## Troubleshooting
- `Permission denied (publickey)`: check that the public key is registered, the private key is loaded, and the remote uses SSH.
- `Repository not found`: verify owner/name and account access.
- Existing `origin`: use `git remote -v` and `set-url`; do not add a duplicate.
- Do not paste a private key, passphrase, or personal access token into notes or chat.
