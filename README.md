# Secure push demo

A small sample app used to try out the checks that stop secrets, customer data and open API routes
from reaching the main branch. All data here is made up.

## Set up once

```bash
brew install gitleaks pre-commit osv-scanner
python3 -m venv .venv && .venv/bin/pip install -r requirements-dev.txt
pre-commit install
```

## What runs when

| When | Checks |
| - | - |
| Commit | Blocked files, secrets, customer data, code style |
| Push | All of the above, every commit's history, tests, API login test, library scan, pipeline file check |
| Pull request | The same again, a code scan (Semgrep), then the Claude review |

Run everything by hand: `pre-commit run --all-files --hook-stage pre-push`

## Claude review key

The pipeline reads it from a GitHub secret, never from a file:

```bash
gh secret set ANTHROPIC_API_KEY
```

To try the review on your own computer, put the key in `.env` (ignored by git), then:

```bash
.venv/bin/pip install -r requirements-review.txt
set -a && source .env && set +a && .venv/bin/python scripts/claude_review.py
```

## Limits of this demo

- `--no-verify` skips the checks on your computer. The pipeline is the gate that cannot be skipped.
- Someone with write access can change the pipeline file in a pull request. With a second person,
  require code owner approval for `.github/`.
- Scanners miss some secrets and most free-text personal data.
A small note.
