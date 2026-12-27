# GitHub Actions & CI/CD: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

GitHub Actions runs predefined jobs when events happen, such as a push or pull request.
Continuous integration (CI) checks changes automatically; continuous delivery or deployment (CD) prepares or releases software after checks pass.

## 2. Real-World Analogy & Practical Example

- **Analogy:** A factory inspection line checks each product before it moves to the next stage.
- **Example:** A pull request starts a job that installs Python dependencies and runs the API tests.

## 3. Prerequisites (Only What I Actually Need)

- **Git and GitHub:** A workflow is stored in a repository on GitHub.
- **Tests:** Automation needs an actual command to run.
- **YAML:** This is the indented text format used to describe workflow steps.

## 4. Core Mechanics (How It Works Step-by-Step)

- A workflow file lives under `.github/workflows/` in the repository.
- A push or pull request triggers a job on a **runner** (a machine that runs the job).
- The runner checks out code, installs dependencies and runs tests.
- GitHub displays the result; later jobs can build and publish an image.
- A GitHub-hosted runner cannot directly reach Minikube on your laptop.

## 5. Minimal Working Example

Create `.github/workflows/tests.yml` in a GitHub repository containing this project:

```yaml
name: API checks
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
      - run: python -m pip install -r requirements.txt
      - run: python -m unittest discover -s tests -v
```

Push the workflow and project files to GitHub, then inspect the **Actions** tab. This runs the existing mocked API tests; it does not yet build an image or deploy a model.

## 6. Common Beginner Mistakes & Gotchas

- **Wrong workflow location:** GitHub looks under `.github/workflows/` at the repository root.
- **Dependencies exist only on your PC:** Install them explicitly in the job.
- **Tests pass but artifact is missing:** Mocked tests do not verify a real model; add an appropriate artifact-backed check separately.
- **Assuming CI deploys to your VM automatically:** A hosted runner has no direct access to local Minikube; arrange access deliberately if needed.

## 7. Going Deeper (Next Steps)

1. Build and scan a Docker image after tests pass.
2. Use protected branches and least-privilege GitHub permissions.
3. Add controlled image publishing and deployment with protected secrets and approvals.
