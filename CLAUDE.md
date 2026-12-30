# Rules for AI coding tools

- Never read, print or commit `.env` or any key file.
- Never put real customer data in code, tests, fixtures or prompts. Use made-up names and `@example.com`.
- Never skip checks with `--no-verify` or `SKIP=`. If a check fails, fix the cause.
- Every new API route needs a login and a check that the record belongs to the caller.
