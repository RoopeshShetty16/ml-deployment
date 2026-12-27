# Git & GitHub: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

Git records changes to project files as snapshots called commits.
GitHub hosts Git repositories so you can share work, review changes and run automation.

## 2. Real-World Analogy & Practical Example

- **Analogy:** Git is a project diary with dated snapshots; GitHub is a shared place to keep that diary.
- **Example:** Commit an API change on a branch and open a pull request so the change can be reviewed and tested.

## 3. Prerequisites (Only What I Actually Need)

- **Files and folders:** Git tracks selected project files, not your whole computer by default.
- **Terminal:** Git commands show and record changes.
- **Sensitive data:** Passwords and private datasets must not be committed.

## 4. Core Mechanics (How It Works Step-by-Step)

- Edit files in a repository (a folder managed by Git).
- Review changes with `git status` and `git diff`.
- Select intended changes, then create a commit.
- Push a branch to GitHub and optionally open a pull request for review.
- CI can run checks on the pull request.

## 5. Minimal Working Example

From the project directory:

```bash
# See changed files and inspect changes without modifying them.
git status --short
git diff
```

Decide what belongs in version control before creating a commit. Do not blindly add model artifacts, datasets, environments or secrets.

## 6. Common Beginner Mistakes & Gotchas

- **Assuming untracked files appear in `git diff`:** Check `git status` too.
- **Adding every file without review:** Stage only intended files; use `.gitignore` for generated or private material.
- **Treating a private repository as a secret store:** Never commit credentials.
- **Confusing local commits with GitHub:** A commit stays local until pushed to a remote repository.

## 7. Going Deeper (Next Steps)

1. Learn branches, pull requests and resolving merge conflicts.
2. Use reviews and automated checks before merging.
3. Learn artifact storage and data versioning for files too large or sensitive for Git.
