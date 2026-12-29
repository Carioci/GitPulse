# Contributing to GitPulse

1. Comment on an issue so others know you are working on it.
2. Fork the repository and create a branch.
3. Install and test: `pip install -e ".[dev]"`, then `pytest`.
4. Open a pull request that explains what changed and why.

## Add an analyzer
Create a file in `gitpulse/analyzers/` with `analyze(root)` returning a list of
`Finding`, add it to `ANALYZERS` in `__init__.py`, and write a test.

Be kind and respectful. We try to review pull requests within 48 hours.
