# Publish to GitHub

**Suggested repository name** `ai-systems-evaluation-and-research`

**Repository description**  
A reproducible, $0-API-cost benchmark comparing local IT support agents on accuracy, reliability, tool use, latency, security, and human review.

The README is the public project landing page. It links to the full research report, methodology, code, cases, and measured results.

## Push the repository

Extract the ZIP, open a shell inside the extracted project folder, and run the commands below. The CLI option requires the GitHub CLI and an authenticated GitHub account. Public visibility makes the research accessible from your portfolio.

```sh
git init -b main
git add .
git commit -m "Publish reproducible AI systems evaluation benchmark"
gh auth login
gh repo create ai-systems-evaluation-and-research --public --source=. --remote=origin --push
```

If you use the browser to create the repository, create an empty public repository and skip the last two commands. Copy the repository's HTTPS clone URL, then run `git remote add origin YOUR_REPOSITORY_URL` and `git push -u origin main`.

Open the published repository and verify that the README renders, the research report and scorecard links open, and the benchmark workflow passes. Pin the repository from your GitHub profile if you want it featured there.
